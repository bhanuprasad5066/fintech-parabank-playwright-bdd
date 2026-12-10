"""Verify Chromium, Firefox, and WebKit browser lifecycle."""

from core.browser_factory import BrowserFactory, BrowserName


def main() -> None:
    browsers: tuple[BrowserName, ...] = (
        "chromium",
        "firefox",
        "webkit",
    )

    for browser_name in browsers:
        print(f"\nTesting browser: {browser_name}")

        with BrowserFactory.create(
            browser_name=browser_name,
            headless=True,
        ) as session:
            assert session.page is not None

            session.page.goto(
                "https://parabank.parasoft.com/parabank/index.htm",
                wait_until="domcontentloaded",
            )

            print(f"Browser: {browser_name}")
            print(f"Page title: {session.page.title()}")
            print("Browser execution successful.")

    print("\nAll browser checks completed.")


if __name__ == "__main__":
    main()
