"""Wires repositories into controllers (simple dependency injection for FastAPI)."""
from controllers.budget_controller import BudgetController
from controllers.expense_controller import ExpenseController
from controllers.summary_controller import SummaryController
from database.mongo import get_db
from repositories.budget_repository import BudgetRepository
from repositories.expense_repository import ExpenseRepository


def get_expense_controller() -> ExpenseController:
    return ExpenseController(ExpenseRepository(get_db()))


def get_budget_controller() -> BudgetController:
    return BudgetController(BudgetRepository(get_db()))


def get_summary_controller() -> SummaryController:
    db = get_db()
    return SummaryController(ExpenseRepository(db), BudgetRepository(db))
