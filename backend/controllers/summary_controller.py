"""Business Logic Layer: combines expenses and budgets into the monthly summary and alerts."""
from models.budget_model import Alert, CategorySummary, MonthlySummary
from models.expense_model import Category
from utils import alerts
from utils.helpers import validate_month


class SummaryController:
    def __init__(self, expense_repo, budget_repo):
        self.expense_repo = expense_repo
        self.budget_repo = budget_repo

    async def get_summary(self, month: str) -> MonthlySummary:
        validate_month(month)
        spent_by_cat = await self.expense_repo.totals_by_category(month)
        limits = {b["category"]: b["limit"] for b in await self.budget_repo.find_by_month(month)}

        rows: list[CategorySummary] = []
        found: list[Alert] = []
        for cat in Category:  # keeps a stable, predictable order
            spent = spent_by_cat.get(cat.value, 0.0)
            limit = limits.get(cat.value)
            if spent == 0 and limit is None:
                continue
            status = alerts.budget_status(spent, limit)
            rows.append(
                CategorySummary(
                    category=cat,
                    spent=spent,
                    limit=limit,
                    percent=alerts.percent_used(spent, limit),
                    status=status,
                )
            )
            if status in (alerts.WARNING, alerts.EXCEEDED):
                found.append(
                    Alert(category=cat, level=status, message=alerts.alert_message(cat.value, status, spent, limit))
                )

        # Exceeded first, so the most urgent alert is at the top.
        found.sort(key=lambda a: a.level != alerts.EXCEEDED)
        return MonthlySummary(
            month=month,
            total_spent=round(sum(spent_by_cat.values()), 2),
            total_budget=round(sum(limits.values()), 2),
            categories=rows,
            alerts=found,
        )
