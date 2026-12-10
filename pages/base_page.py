"""Shared Playwright page-object primitives."""

from __future__ import annotations

from playwright.sync_api import Locator, Page, expect


class BasePage:
    def __init__(self, page: Page, base_url: str) -> None:
        self.page = page
        self.base_url = base_url.rstrip("/")

    def open_path(self, path: str) -> None:
        self.page.goto(
            f"{self.base_url}/{path.lstrip('/')}",
            wait_until="domcontentloaded",
        )

    def locator(self, selector: str) -> Locator:
        return self.page.locator(selector)

    def expect_text(self, selector: str, text: str) -> None:
        expect(self.locator(selector)).to_contain_text(text)
