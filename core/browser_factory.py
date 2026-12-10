"""Synchronous Playwright browser lifecycle management."""

from __future__ import annotations

from types import TracebackType
from typing import Literal, cast

from playwright.sync_api import (
    Browser,
    BrowserContext,
    BrowserType,
    Page,
    Playwright,
    sync_playwright,
)

from config.settings import Settings, get_settings
from core.logger import get_logger

BrowserName = Literal["chromium", "firefox", "webkit"]


class BrowserManager:
    """Context-managed owner of a Playwright browser, context, and page."""

    def __init__(
        self,
        settings: Settings | None = None,
        browser_name: BrowserName | None = None,
        headless: bool | None = None,
    ) -> None:
        self.settings = settings or get_settings()
        self.browser_name = browser_name or cast(BrowserName, self.settings.browser)
        self.headless = self.settings.headless if headless is None else headless
        self._playwright: Playwright | None = None
        self.browser: Browser | None = None
        self.context: BrowserContext | None = None
        self.page: Page | None = None
        self.logger = get_logger("parabank.browser", self.settings.log_dir, self.settings.log_level)

    def __enter__(self) -> BrowserManager:
        """Start the selected browser and create an isolated page."""
        self._playwright = sync_playwright().start()
        try:
            browser_type = self._resolve_browser_type(self._playwright, self.browser_name)
            self.browser = browser_type.launch(headless=self.headless)
            self.context = self.browser.new_context()
            self.page = self.context.new_page()
            self.page.set_default_timeout(self.settings.timeout_ms)
            self.page.set_default_navigation_timeout(self.settings.navigation_timeout_ms)
            self.logger.info("Started %s browser", self.browser_name)
            return self
        except Exception:
            self.close()
            raise

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        """Release browser resources even when the calling test fails."""
        self.close()

    def close(self) -> None:
        """Close resources in reverse creation order; safe to call repeatedly."""
        if self.context is not None:
            self.context.close()
            self.context = None
        if self.browser is not None:
            self.browser.close()
            self.browser = None
        if self._playwright is not None:
            self._playwright.stop()
            self._playwright = None
        self.page = None

    @staticmethod
    def _resolve_browser_type(playwright: Playwright, browser_name: BrowserName) -> BrowserType:
        """Resolve a browser engine through an explicit mapping."""
        browser_types: dict[str, BrowserType] = {
            "chromium": playwright.chromium,
            "firefox": playwright.firefox,
            "webkit": playwright.webkit,
        }
        return browser_types[browser_name]


class BrowserFactory:
    """Factory for context-managed Chromium, Firefox, and WebKit sessions."""

    @staticmethod
    def create(
        settings: Settings | None = None,
        browser_name: BrowserName | None = None,
        headless: bool | None = None,
    ) -> BrowserManager:
        """Return a browser manager configured from settings or overrides."""
        return BrowserManager(settings, browser_name, headless)
