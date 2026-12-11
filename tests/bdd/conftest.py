"""Shared fixtures for BDD scenarios."""

from collections.abc import Generator

import pytest
from playwright.sync_api import Page

from core.browser_factory import BrowserFactory


@pytest.fixture
def browser_page() -> Generator[Page, None, None]:
    """Provide a managed Chromium page for a BDD scenario."""
    with BrowserFactory.create(
        browser_name="chromium",
        headless=False,
    ) as browser_manager:
        page = browser_manager.page

        assert page is not None, "Browser page was not initialized"

        yield page


@pytest.fixture
def scenario_context() -> dict[str, object]:
    """Store data shared between steps in one scenario."""
    return {}
