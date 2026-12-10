"""Reusable, typed Playwright page-object primitives."""

from __future__ import annotations

from playwright.sync_api import Locator, Page

from config.settings import Settings, get_settings
from core.logger import get_logger


class BasePage:
    """Base class centralizing common browser interactions for Page Objects."""

    def __init__(self, page: Page, settings: Settings | None = None) -> None:
        self.page = page
        self.settings = settings or get_settings()
        self.logger = get_logger("parabank.pages", self.settings.log_dir, self.settings.log_level)

    def navigate(self, url: str) -> None:
        """Navigate and wait until the DOM is ready."""
        self.logger.info("Navigating to %s", url)
        self.page.goto(url, wait_until="domcontentloaded")

    def locator(self, selector: str) -> Locator:
        """Create a locator; prefer role, label, or test-id selectors."""
        return self.page.locator(selector)

    def click(self, selector: str) -> None:
        """Click an actionable element using the configured timeout."""
        self.locator(selector).click(timeout=self.settings.timeout_ms)

    def fill(self, selector: str, value: str) -> None:
        """Fill an input using the configured timeout."""
        self.locator(selector).fill(value, timeout=self.settings.timeout_ms)

    def text_content(self, selector: str) -> str:
        """Return element text, using an empty string for a null text node."""
        return self.locator(selector).text_content(timeout=self.settings.timeout_ms) or ""

    def is_visible(self, selector: str) -> bool:
        """Return whether the locator is visible."""
        return self.locator(selector).is_visible()

    def wait_for_url(self, url: str) -> None:
        """Wait for a URL or Playwright glob pattern."""
        self.page.wait_for_url(url, timeout=self.settings.navigation_timeout_ms)

    def title(self) -> str:
        """Return the current page title."""
        return self.page.title()
