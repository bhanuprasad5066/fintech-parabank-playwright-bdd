# Phase 3 — Dynamic Seeding & Page Objects

## Scope
- Faker-backed registration data and UUID-based unique usernames.
- Page Objects for the ParaBank home, registration, and account overview pages.
- CustomerSeeder to register isolated customers through the UI.
- Unit tests for test-data generation.

## Apply
Merge the archive folders into the repository root. Do not overwrite Phase 1/2 files.

Add to `requirements.txt`:
```text
Faker>=30.0,<40
```

Add the same dependency to the Mypy pre-commit hook's `additional_dependencies`:
```yaml
- Faker>=30.0,<40
```

Install dependencies:
```powershell
python -m pip install -r requirements.txt
```

Use the ParaBank context URL `https://parabank.parasoft.com/parabank` or pass your configured base URL to `CustomerSeeder`.

## Validate
```powershell
python -m pytest tests/unit -v
python -m ruff check .
python -m ruff format .
python -m mypy config core models utilities pages services test_data tests
python -m pre_commit run --all-files
```

## Browser smoke test
With an existing Playwright `Page` from the Phase 2 BrowserFactory:
```python
customer = CustomerSeeder("https://parabank.parasoft.com/parabank").seed(page)
print(customer.username)
```

Use this only against the ParaBank demo environment. Generated records may persist, and the public service is shared; avoid parallel registration runs.
