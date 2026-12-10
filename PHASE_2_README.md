# Phase 2 — Core Engine & Financial Property Testing

## Added modules
- `core/browser_factory.py`: managed synchronous Playwright browser lifecycle.
- `core/base_page.py`: typed reusable page-object operations.
- `utilities/financial_calculator.py`: Decimal-based transfer and DTI calculations.
- `models/ledger_models.py`: Pydantic v2 account, transaction, and loan models.
- `tests/unit/test_ledger_math.py`: Hypothesis property-based financial invariants.

## Financial policy definition
DTI = (existing monthly debt + proposed monthly loan payment) /
gross monthly income * 100. The default 36% threshold is a configurable
framework example, not a claim about ParaBank's actual underwriting policy.

## Browser usage
```python
from core.browser_factory import BrowserFactory

with BrowserFactory.create(browser_name="chromium", headless=True) as session:
    assert session.page is not None
    session.page.goto("https://parabank.parasoft.com/parabank/index.htm")
```

Install the browser engines with:
`python -m playwright install chromium firefox webkit`
