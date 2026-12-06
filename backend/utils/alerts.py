"""Budget alert rules."""
from typing import Optional

WARNING_RATIO = 0.8  # warn at 80% of the budget

OK = "ok"
WARNING = "warning"
EXCEEDED = "exceeded"
NO_BUDGET = "no_budget"


def budget_status(spent: float, limit: Optional[float]) -> str:
    if limit is None:
        return NO_BUDGET
    if spent >= limit:
        return EXCEEDED
    if spent >= limit * WARNING_RATIO:
        return WARNING
    return OK


def percent_used(spent: float, limit: Optional[float]) -> Optional[float]:
    if not limit:
        return None
    return round(spent / limit * 100, 1)


def alert_message(category: str, status: str, spent: float, limit: float) -> str:
    if status == EXCEEDED:
        return f"{category}: over budget by ₹{spent - limit:,.2f} (₹{spent:,.2f} of ₹{limit:,.2f} spent)."
    return f"{category}: {percent_used(spent, limit)}% of budget used (₹{spent:,.2f} of ₹{limit:,.2f})."
