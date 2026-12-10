"""Pydantic models for account, transaction, and loan data."""

from __future__ import annotations

from datetime import UTC, datetime
from decimal import Decimal
from enum import StrEnum
from typing import Self
from uuid import uuid4

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from utilities.financial_calculator import to_money


class AccountStatus(StrEnum):
    """Bank account lifecycle status."""

    ACTIVE = "active"
    FROZEN = "frozen"
    CLOSED = "closed"


class TransactionType(StrEnum):
    """Ledger transaction category."""

    DEPOSIT = "deposit"
    WITHDRAWAL = "withdrawal"
    TRANSFER = "transfer"
    BILL_PAYMENT = "bill_payment"


class BankAccount(BaseModel):
    """Validated account snapshot."""

    model_config = ConfigDict(
        str_strip_whitespace=True, validate_assignment=True, use_enum_values=True
    )

    account_id: str = Field(min_length=1)
    customer_id: str = Field(min_length=1)
    account_type: str = Field(min_length=1)
    balance: Decimal
    status: AccountStatus = AccountStatus.ACTIVE
    currency: str = Field(default="USD", pattern="^[A-Z]{3}$")

    @field_validator("balance", mode="before")
    @classmethod
    def normalize_balance(cls, value: object) -> Decimal:
        """Normalize balance to two decimal places."""
        return to_money(Decimal(str(value)))

    @field_validator("balance")
    @classmethod
    def reject_negative_balance(cls, value: Decimal) -> Decimal:
        """Reject negative account balances."""
        if value < Decimal("0.00"):
            raise ValueError("Account balance cannot be negative")
        return value


class LedgerTransaction(BaseModel):
    """Immutable ledger transaction."""

    model_config = ConfigDict(frozen=True, str_strip_whitespace=True)

    transaction_id: str = Field(default_factory=lambda: str(uuid4()))
    transaction_type: TransactionType
    source_account_id: str = Field(min_length=1)
    destination_account_id: str | None = None
    amount: Decimal
    currency: str = Field(default="USD", pattern="^[A-Z]{3}$")
    description: str = Field(default="", max_length=250)
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))

    @field_validator("amount", mode="before")
    @classmethod
    def normalize_amount(cls, value: object) -> Decimal:
        """Normalize amount to cents."""
        return to_money(Decimal(str(value)))

    @field_validator("amount")
    @classmethod
    def require_positive_amount(cls, value: Decimal) -> Decimal:
        """Require a strictly positive amount."""
        if value <= Decimal("0.00"):
            raise ValueError("Transaction amount must be greater than zero")
        return value

    @model_validator(mode="after")
    def validate_transfer_accounts(self) -> Self:
        """Transfers require distinct source and destination accounts."""
        if self.transaction_type == TransactionType.TRANSFER:
            if not self.destination_account_id:
                raise ValueError("Transfers require a destination account")
            if self.destination_account_id == self.source_account_id:
                raise ValueError("Source and destination accounts must differ")
        return self


class LoanApplication(BaseModel):
    """Loan affordability inputs using a monthly debt-to-income policy."""

    model_config = ConfigDict(str_strip_whitespace=True)

    applicant_id: str = Field(min_length=1)
    requested_loan_amount: Decimal
    monthly_gross_income: Decimal
    existing_monthly_debt: Decimal = Decimal("0.00")
    proposed_monthly_loan_payment: Decimal = Decimal("0.00")
    maximum_dti_percent: Decimal = Decimal("36.00")

    @field_validator(
        "requested_loan_amount",
        "monthly_gross_income",
        "existing_monthly_debt",
        "proposed_monthly_loan_payment",
        "maximum_dti_percent",
        mode="before",
    )
    @classmethod
    def normalize_financial_inputs(cls, value: object) -> Decimal:
        """Normalize financial values to currency precision."""
        return to_money(Decimal(str(value)))

    @model_validator(mode="after")
    def validate_inputs(self) -> Self:
        """Validate positive loan/income and non-negative debt/payment."""
        if self.requested_loan_amount <= Decimal("0.00"):
            raise ValueError("Requested loan amount must be greater than zero")
        if self.monthly_gross_income <= Decimal("0.00"):
            raise ValueError("Monthly gross income must be greater than zero")
        if self.existing_monthly_debt < Decimal("0.00"):
            raise ValueError("Existing monthly debt cannot be negative")
        if self.proposed_monthly_loan_payment < Decimal("0.00"):
            raise ValueError("Proposed monthly loan payment cannot be negative")
        if not Decimal("0.00") <= self.maximum_dti_percent <= Decimal("100.00"):
            raise ValueError("Maximum DTI percentage must be between 0 and 100")
        return self

    @property
    def projected_dti_percent(self) -> Decimal:
        """Calculate DTI including the proposed loan payment."""
        debt = self.existing_monthly_debt + self.proposed_monthly_loan_payment
        return (debt / self.monthly_gross_income * Decimal("100")).quantize(Decimal("0.01"))

    @property
    def is_within_dti_limit(self) -> bool:
        """Return whether projected DTI meets the configured limit."""
        return self.projected_dti_percent <= self.maximum_dti_percent
