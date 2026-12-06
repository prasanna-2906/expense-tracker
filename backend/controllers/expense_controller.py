"""Business Logic Layer for expenses."""
from typing import Optional

from models.expense_model import ExpenseIn, ExpenseOut
from utils.errors import NotFoundError
from utils.helpers import validate_month


class ExpenseController:
    def __init__(self, repo):
        self.repo = repo

    @staticmethod
    def _to_document(data: ExpenseIn) -> dict:
        return {
            "amount": data.amount,
            "category": data.category.value,
            "date": data.date.isoformat(),  # stored as 'YYYY-MM-DD'
            "note": data.note,
        }

    async def create(self, data: ExpenseIn) -> ExpenseOut:
        saved = await self.repo.insert(self._to_document(data))
        return ExpenseOut(**saved)

    async def list(self, month: Optional[str] = None, category: Optional[str] = None) -> list[ExpenseOut]:
        if month:
            validate_month(month)
        rows = await self.repo.find(month=month, category=category)
        return [ExpenseOut(**r) for r in rows]

    async def get(self, expense_id: str) -> ExpenseOut:
        row = await self.repo.get(expense_id)
        if not row:
            raise NotFoundError("Expense not found.")
        return ExpenseOut(**row)

    async def update(self, expense_id: str, data: ExpenseIn) -> ExpenseOut:
        row = await self.repo.update(expense_id, self._to_document(data))
        if not row:
            raise NotFoundError("Expense not found.")
        return ExpenseOut(**row)

    async def delete(self, expense_id: str) -> None:
        if not await self.repo.delete(expense_id):
            raise NotFoundError("Expense not found.")
