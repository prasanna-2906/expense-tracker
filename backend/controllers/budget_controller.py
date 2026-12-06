"""Business Logic Layer for budgets."""
from models.budget_model import BudgetIn, BudgetOut
from utils.errors import NotFoundError
from utils.helpers import validate_month


class BudgetController:
    def __init__(self, repo):
        self.repo = repo

    async def set_budget(self, data: BudgetIn) -> BudgetOut:
        saved = await self.repo.upsert(data.category.value, data.month, data.limit)
        return BudgetOut(**saved)

    async def list(self, month: str) -> list[BudgetOut]:
        validate_month(month)
        return [BudgetOut(**r) for r in await self.repo.find_by_month(month)]

    async def delete(self, budget_id: str) -> None:
        if not await self.repo.delete(budget_id):
            raise NotFoundError("Budget not found.")
