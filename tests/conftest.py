"""Shared fixtures for automated tests."""

from collections.abc import Generator

import pytest
from playwright.sync_api import Page

from core.browser_factory import BrowserFactory


@pytest.fixture
def browser_page() -> Generator[Page, None, None]:
    """Provide a managed Chromium page for a test."""
    with BrowserFactory.create(
        browser_name="chromium",
        headless=False,
    ) as browser_manager:
        page = browser_manager.page

        assert page is not None, "Browser page was not initialized"

        yield page
