"""Property-based tests for banking balance and loan invariants."""

from decimal import ROUND_HALF_UP, Decimal

import pytest
from hypothesis import given, settings
from hypothesis import strategies as st
from pydantic import ValidationError

from models.ledger_models import (
    BankAccount,
    LedgerTransaction,
    LoanApplication,
    TransactionType,
)
from utilities.financial_calculator import (
    balance_is_conserved,
    calculate_debt_to_income_ratio,
    calculate_transfer,
    loan_is_within_dti_limit,
    to_money,
)


@given(
    sender=st.integers(min_value=1, max_value=100_000_000),
    receiver=st.integers(min_value=0, max_value=100_000_000),
    transfer=st.integers(min_value=1, max_value=100_000_000),
)
@settings(max_examples=300)
def test_transfer_conserves_total_balance(sender: int, receiver: int, transfer: int) -> None:
    """Every valid transfer preserves the combined account balance."""
    cents = min(sender, transfer)
    sender_before = Decimal(sender) / Decimal("100")
    receiver_before = Decimal(receiver) / Decimal("100")
    amount = Decimal(cents) / Decimal("100")

    sender_after, receiver_after = calculate_transfer(sender_before, receiver_before, amount)

    assert sender_after >= Decimal("0.00")
    assert balance_is_conserved(
        sender_before + receiver_before,
        sender_after + receiver_after,
    )


@given(
    sender=st.integers(min_value=1, max_value=100_000_000),
    receiver=st.integers(min_value=0, max_value=100_000_000),
    excess=st.integers(min_value=1, max_value=1_000_000),
)
def test_transfer_rejects_overdraft(sender: int, receiver: int, excess: int) -> None:
    """Transfers greater than available funds are rejected."""
    with pytest.raises(ValueError, match="Insufficient funds"):
        calculate_transfer(
            Decimal(sender) / Decimal("100"),
            Decimal(receiver) / Decimal("100"),
            Decimal(sender + excess) / Decimal("100"),
        )


@given(amount=st.integers(min_value=-100_000, max_value=0))
def test_transfer_rejects_zero_and_negative_amounts(amount: int) -> None:
    """Zero and negative transfers are rejected."""
    with pytest.raises(ValueError, match="greater than zero"):
        calculate_transfer(
            Decimal("100.00"),
            Decimal("50.00"),
            Decimal(amount) / Decimal("100"),
        )


@given(
    income_cents=st.integers(min_value=1, max_value=100_000_000),
    debt_cents=st.integers(min_value=0, max_value=100_000_000),
)
def test_dti_ratio_matches_debt_over_income(income_cents: int, debt_cents: int) -> None:
    """DTI equals monthly debt divided by monthly gross income."""
    income = Decimal(income_cents) / Decimal("100")
    debt = Decimal(debt_cents) / Decimal("100")

    expected = (debt / income * Decimal("100")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    assert calculate_debt_to_income_ratio(debt, income) == expected


@given(
    income_cents=st.integers(min_value=1, max_value=100_000_000),
    debt_cents=st.integers(min_value=0, max_value=100_000_000),
)
def test_loan_eligibility_obeys_dti_threshold(income_cents: int, debt_cents: int) -> None:
    """Loan eligibility matches the 36 percent DTI policy threshold."""
    income = Decimal(income_cents) / Decimal("100")
    debt = Decimal(debt_cents) / Decimal("100")
    ratio = calculate_debt_to_income_ratio(debt, income)

    assert loan_is_within_dti_limit(debt, income) == (ratio <= Decimal("36.00"))


def test_money_rounding_uses_half_up() -> None:
    """Currency values use conventional half-up rounding."""
    assert to_money(Decimal("12.345")) == Decimal("12.35")
    assert to_money(Decimal("12.344")) == Decimal("12.34")


def test_bank_account_rejects_negative_balance() -> None:
    """Account model rejects negative balances."""
    with pytest.raises(ValidationError, match="cannot be negative"):
        BankAccount(
            account_id="1001",
            customer_id="customer-1",
            account_type="CHECKING",
            balance=Decimal("-0.01"),
        )


def test_transfer_transaction_requires_destination() -> None:
    """Transfer transactions require a destination account."""
    with pytest.raises(ValidationError, match="destination account"):
        LedgerTransaction(
            transaction_type=TransactionType.TRANSFER,
            source_account_id="1001",
            amount=Decimal("10.00"),
        )


def test_loan_application_includes_proposed_payment_in_dti() -> None:
    """Projected DTI includes existing debt and proposed monthly payment."""
    application = LoanApplication(
        applicant_id="customer-1",
        requested_loan_amount=Decimal("5000.00"),
        monthly_gross_income=Decimal("5000.00"),
        existing_monthly_debt=Decimal("1000.00"),
        proposed_monthly_loan_payment=Decimal("500.00"),
        maximum_dti_percent=Decimal("36.00"),
    )

    assert application.projected_dti_percent == Decimal("30.00")
    assert application.is_within_dti_limit is True
