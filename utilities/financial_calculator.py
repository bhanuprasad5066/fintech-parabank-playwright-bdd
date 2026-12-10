"""Exact-decimal calculations for banking ledger invariants."""

from __future__ import annotations

from decimal import ROUND_HALF_UP, Decimal, InvalidOperation

CENT = Decimal("0.01")
ZERO = Decimal("0.00")


def to_money(value: Decimal | str | int) -> Decimal:
    """Convert a finite numeric value to cents using half-up rounding."""
    try:
        amount = value if isinstance(value, Decimal) else Decimal(value)
    except (InvalidOperation, ValueError) as error:
        raise ValueError(f"Invalid monetary value: {value!r}") from error
    if not amount.is_finite():
        raise ValueError("Monetary values must be finite")
    return amount.quantize(CENT, rounding=ROUND_HALF_UP)


def calculate_transfer(
    sender_balance: Decimal,
    receiver_balance: Decimal,
    amount: Decimal,
) -> tuple[Decimal, Decimal]:
    """Calculate transfer balances and enforce positive amount/no overdraft."""
    sender = to_money(sender_balance)
    receiver = to_money(receiver_balance)
    transfer = to_money(amount)
    if transfer <= ZERO:
        raise ValueError("Transfer amount must be greater than zero")
    if sender < transfer:
        raise ValueError("Insufficient funds")
    sender_after = to_money(sender - transfer)
    receiver_after = to_money(receiver + transfer)
    if to_money(sender_after + receiver_after) != to_money(sender + receiver):
        raise ArithmeticError("Transfer violated balance conservation")
    return sender_after, receiver_after


def balance_is_conserved(opening_total: Decimal, closing_total: Decimal) -> bool:
    """Compare two ledger totals at currency precision."""
    return to_money(opening_total) == to_money(closing_total)


def calculate_debt_to_income_ratio(
    monthly_debt: Decimal,
    monthly_gross_income: Decimal,
) -> Decimal:
    """Return monthly debt divided by gross monthly income, expressed as percent."""
    debt = to_money(monthly_debt)
    income = to_money(monthly_gross_income)
    if debt < ZERO:
        raise ValueError("Monthly debt cannot be negative")
    if income <= ZERO:
        raise ValueError("Monthly gross income must be greater than zero")
    return ((debt / income) * Decimal("100")).quantize(CENT, rounding=ROUND_HALF_UP)


def loan_is_within_dti_limit(
    monthly_debt: Decimal,
    monthly_gross_income: Decimal,
    maximum_dti_percent: Decimal = Decimal("36.00"),
) -> bool:
    """Return whether DTI is within the supplied percentage threshold."""
    limit = to_money(maximum_dti_percent)
    if not ZERO <= limit <= Decimal("100.00"):
        raise ValueError("Maximum DTI percentage must be between 0 and 100")
    return calculate_debt_to_income_ratio(monthly_debt, monthly_gross_income) <= limit
