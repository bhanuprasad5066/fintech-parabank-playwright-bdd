# FinTech Banking UI & BDD Automation Framework

### Enterprise-Style Test Automation | Playwright | Python | Pytest | BDD | REST API | Docker | GitHub Actions

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://www.python.org/)
[![Playwright](https://img.shields.io/badge/Playwright-Automation-green.svg)](https://playwright.dev/python/)
[![Pytest](https://img.shields.io/badge/Pytest-Testing-orange.svg)](https://pytest.org/)
[![BDD](https://img.shields.io/badge/BDD-Pytest--BDD-brightgreen.svg)](https://pytest-bdd.readthedocs.io/)
[![Docker](https://img.shields.io/badge/Docker-Containerized-blue.svg)](https://www.docker.com/)
[![CI](https://img.shields.io/badge/CI-GitHub%20Actions-black.svg)](https://github.com/features/actions)

A scalable, maintainable, and production-oriented test automation framework designed to validate banking application workflows through **UI automation, API testing, behavior-driven development, data-driven testing, and financial reconciliation**.

The framework uses Python and Playwright to automate customer registration, authentication, account operations, and banking-related validations against the ParaBank application.

---

## Table of Contents

- [Project Overview](#project-overview)
- [Key Features](#key-features)
- [Technology Stack](#technology-stack)
- [Framework Architecture](#framework-architecture)
- [Project Structure](#project-structure)
- [Installation and Setup](#installation-and-setup)
- [Configuration](#configuration)
- [Test Execution](#test-execution)
- [BDD Testing](#bdd-testing)
- [API Testing](#api-testing)
- [Docker Execution](#docker-execution)
- [CI/CD Pipeline](#cicd-pipeline)
- [Code Quality and Security](#code-quality-and-security)
- [Test Reporting](#test-reporting)
- [Future Enhancements](#future-enhancements)
- [Author](#author)

---

## Project Overview

This project demonstrates the design and implementation of a modern banking test automation framework following software engineering and QA automation best practices.

The framework focuses on validating critical banking application functionality while maintaining clear separation between test scenarios, application interactions, business logic, test data, and configuration.

It combines multiple testing approaches:

- UI functional automation.
- REST API integration testing.
- Behavior-Driven Development (BDD).
- Data-driven and property-based testing.
- UI/API data reconciliation.
- Accessibility and non-functional testing.
- Static code analysis and dependency security auditing.
- Containerized test execution.
- Continuous Integration using GitHub Actions.

**Application Under Test:** ParaBank  
**Application URL:** https://parabank.parasoft.com/parabank/

---

## Key Features

### 1. UI Automation

- Browser automation using Playwright.
- Page Object Model (POM) implementation.
- Reusable browser factory.
- Centralized browser and timeout configuration.
- Headless browser execution.
- Customer registration and authentication workflows.
- Account overview validations.

### 2. API Testing

- Reusable HTTP API client.
- Centralized API service layer.
- Customer and account endpoint validation.
- API response validation.
- UI/API account data reconciliation.

### 3. Behavior-Driven Development

- Gherkin-based feature specifications.
- Reusable pytest-bdd step definitions.
- Business-readable test scenarios.
- Separation of business behavior from implementation details.

### 4. Test Data Management

- Dynamic customer data generation.
- Faker-based test data.
- Unique customer registration data.
- Reusable customer data factories.
- Pydantic-based data validation.
- Hypothesis-based property testing.

### 5. Quality Engineering

- Ruff linting and formatting.
- Mypy static type checking.
- Bandit security scanning.
- pip-audit dependency vulnerability scanning.
- Pre-commit hooks.
- Pytest coverage reporting.

### 6. DevOps and Containerization

- Docker-based test execution.
- Python 3.11 container environment.
- Playwright Chromium browser installation.
- GitHub Actions CI workflow.
- Separate test execution profiles.

---

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python 3.11+ |
| UI Automation | Playwright |
| Test Framework | Pytest |
| BDD | Pytest-BDD |
| API Testing | Requests |
| Data Validation | Pydantic |
| Test Data Generation | Faker |
| Property-Based Testing | Hypothesis |
| Static Type Checking | Mypy |
| Linting and Formatting | Ruff |
| Security Scanning | Bandit |
| Dependency Auditing | pip-audit |
| Test Coverage | pytest-cov |
| Containerization | Docker |
| CI/CD | GitHub Actions |
| Version Control | Git and GitHub |

---

## Framework Architecture

The framework follows a layered architecture to improve maintainability, extensibility, and reusability.

```text
                 TEST EXECUTION LAYER
                          |
             +------------+------------+
             |            |            |
           Pytest        BDD        Integration
             |            |            |
             +------------+------------+
                          |
                 APPLICATION LAYER
                          |
                  Page Object Model
                          |
             +------------+------------+
             |                         |
         UI Components             API Services
             |                         |
             +------------+------------+
                          |
                    CORE ENGINE
                          |
             +------------+------------+
             |            |            |
         Browser       Settings      Logging
         Factory       Manager       Utilities
                          |
                  TEST DATA LAYER
                          |
                 Customer Factories
                 Dynamic Test Data
                 Data Validation
```

### Architectural Principles

- Separation of concerns.
- Reusable components.
- Centralized configuration.
- Maintainable Page Object Model.
- Independent test layers.
- Data-driven execution.
- Explicit assertions.
- Scalable test organization.

---

## Project Structure

```text
fintech-parabank-playwright-bdd/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── api/
│   ├── api_client.py
│   └── parabank_service.py
│
├── config/
│   ├── settings.py
│   └── ...
│
├── core/
│   ├── browser_factory.py
│   └── ...
│
├── features/
│   └── customer_registration.feature
│
├── pages/
│   ├── home_page.py
│   ├── registration_page.py
│   └── accounts_overview_page.py
│
├── services/
│   └── customer_seeder.py
│
├── test_data/
│   └── customer_factory.py
│
├── tests/
│   ├── unit/
│   ├── integration/
│   │   └── api/
│   ├── bdd/
│   └── conftest.py
│
├── utilities/
│
├── scripts/
│   └── run_tests.ps1
│
├── reports/
├── logs/
│
├── Dockerfile
├── .dockerignore
├── .pre-commit-config.yaml
├── pyproject.toml
├── requirements.txt
└── README.md
```

---

## Installation and Setup

### Prerequisites

Install the following:

- Python 3.11 or later.
- Git.
- Docker Desktop (optional).
- PowerShell (for the Windows test runner).

### 1. Clone the repository

```bash
git clone https://github.com/bhanuprasad5066/fintech-parabank-playwright-bdd.git

cd fintech-parabank-playwright-bdd
```

### 2. Create a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv

.venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
python3 -m venv .venv

source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip

pip install -r requirements.txt
```

### 4. Install Playwright Chromium

```bash
python -m playwright install chromium
```

For Linux environments:

```bash
python -m playwright install --with-deps chromium
```

### 5. Verify installation

```bash
python --version

pytest --version

playwright --version
```

---

## Configuration

Framework configuration is centralized in the configuration module.

The framework supports environment-specific settings and environment variable overrides.

Important configuration properties include:

| Setting | Description |
|---|---|
| `environment` | Execution environment |
| `base_url` | Banking application URL |
| `api_base_url` | Banking API base URL |
| `browser` | Browser selection |
| `headless` | Headless execution |
| `timeout_ms` | Default operation timeout |
| `navigation_timeout_ms` | Navigation timeout |
| `log_level` | Logging level |
| `log_dir` | Log directory |

Environment variables use the `PARABANK_` prefix.

Example PowerShell configuration:

```powershell
$env:PARABANK_ENVIRONMENT = "qa"

$env:PARABANK_BROWSER = "chromium"

$env:PARABANK_HEADLESS = "true"

$env:PARABANK_TIMEOUT_MS = "10000"
```

Avoid committing credentials, passwords, tokens, or other secrets to source control.

---

## Test Execution

The framework supports individual test execution profiles.

### Run the complete test suite

```bash
pytest -v
```

### Run unit tests

```bash
pytest tests/unit -v
```

### Run API integration tests

```bash
pytest tests/integration/api -v
```

### Run UI integration tests

```bash
pytest tests/integration/test_customer_seeding.py -v
```

### Run BDD tests

```bash
pytest tests/bdd -v
```

### Windows PowerShell Test Runner

The project includes a reusable PowerShell test execution script.

Run individual profiles:

```powershell
.\scripts\run_tests.ps1 -Profile unit
```

```powershell
.\scripts\run_tests.ps1 -Profile api
```

```powershell
.\scripts\run_tests.ps1 -Profile ui
```

```powershell
.\scripts\run_tests.ps1 -Profile bdd
```

Run everything:

```powershell
.\scripts\run_tests.ps1 -Profile all
```

The runner preserves pytest's exit code so that test failures can be detected by automation tools.

---

## BDD Testing

The framework uses pytest-bdd to implement behavior-driven testing.

Feature files describe application behavior using Gherkin syntax.

Example:

```gherkin
Feature: Customer Registration

  Scenario: Successfully register a new customer

    Given the customer opens the ParaBank application
    When the customer navigates to registration
    And the customer submits valid registration details
    Then the customer registration should be successful
    And the customer should be able to access account overview
```

BDD provides a readable layer between business requirements and automated test implementation.

---

## API Testing

The API layer provides reusable functionality for communicating with ParaBank services.

Key responsibilities:

- HTTP request handling.
- API response processing.
- Customer data retrieval.
- Account information retrieval.
- API-level validations.
- UI/API reconciliation.

The integration tests validate consistency between account information displayed in the UI and information returned by the API.

---

## Docker Execution

The project supports containerized test execution.

### Build the Docker image

```bash
docker build -t fintech-banking-automation:latest .
```

### Run the complete test suite

```bash
docker run --rm fintech-banking-automation:latest
```

### Benefits

- Consistent execution environment.
- Reduced local environment dependency.
- Reproducible browser installation.
- Headless Chromium execution.
- Easier CI/CD integration.

---

## CI/CD Pipeline

The project includes a GitHub Actions workflow:

```text
.github/workflows/ci.yml
```

The pipeline is designed to execute on pushes and pull requests targeting the configured main development branch.

### Pipeline stages

```text
       Developer Push / Pull Request
                    |
                    v
              Checkout Code
                    |
                    v
             Setup Python 3.11
                    |
                    v
            Install Dependencies
                    |
                    v
          Install Chromium Browser
                    |
                    v
               Ruff Lint
                    |
                    v
             Ruff Format Check
                    |
                    v
              Mypy Type Check
                    |
                    v
             Bandit Security Scan
                    |
                    v
          Dependency Vulnerability Audit
                    |
                    v
             Execute Test Suite
                    |
                    v
              CI Result
```

### Quality Gates

| Quality Gate | Tool |
|---|---|
| Code linting | Ruff |
| Code formatting | Ruff |
| Static type checking | Mypy |
| Security scanning | Bandit |
| Dependency auditing | pip-audit |
| Automated testing | Pytest |

Workflow execution:

[View GitHub Actions](https://github.com/bhanuprasad5066/fintech-parabank-playwright-bdd/actions)

---

## Code Quality and Security

The framework integrates multiple engineering quality gates.

### Ruff

```bash
ruff check .
```

### Ruff Format

```bash
ruff format --check .
```

### Mypy

```bash
mypy config core api services pages test_data tests
```

### Bandit

```bash
bandit -r config core api services pages test_data
```

### pip-audit

```bash
pip-audit
```

### Pre-commit

```bash
pre-commit run --all-files
```

These checks help maintain consistent code quality and identify potential issues before code reaches the repository.

---

## Test Reporting

The framework uses pytest-cov for test coverage.

Coverage is configured through `pyproject.toml`.

Run:

```bash
pytest --cov=config --cov=core --cov-report=term-missing
```

HTML coverage reports are generated under:

```text
reports/coverage/
```

---

## Future Enhancements

Planned areas for continued development:

- Allure reporting integration.
- Parallel test execution.
- Multi-browser execution.
- Advanced API contract testing.
- Performance testing.
- Enhanced accessibility testing.
- Automated test result publishing.
- Docker Compose-based execution.
- Environment-specific CI/CD deployments.
- Improved test observability and diagnostics.

---

## Author

**Bhanu Prasad**

Software Engineer | QA Automation | Python | Playwright | API Testing | BDD | CI/CD

GitHub: [@bhanuprasad5066](https://github.com/bhanuprasad5066)

Project Repository:

[FinTech Banking UI & BDD Automation Framework](https://github.com/bhanuprasad5066/fintech-parabank-playwright-bdd)

---

### Project Objective

To demonstrate the engineering of a maintainable, scalable, and reusable banking automation framework that combines UI automation, API validation, BDD, software quality engineering, and DevOps practices.
