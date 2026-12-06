import asyncio
from datetime import date

import pytest

from controllers.budget_controller import BudgetController
from controllers.expense_controller import ExpenseController
from controllers.summary_controller import SummaryController
from models.budget_model import BudgetIn
from models.expense_model import Category, ExpenseIn
from tests.fakes import FakeBudgetRepo, FakeExpenseRepo
from utils.errors import InvalidInputError, NotFoundError


def run(coro):
    return asyncio.run(coro)


def expense(amount=100, category=Category.FOOD, day=date(2026, 12, 4), note=None):
    return ExpenseIn(amount=amount, category=category, date=day, note=note)


def test_expense_crud():
    ctrl = ExpenseController(FakeExpenseRepo())
    created = run(ctrl.create(expense(120.456, note="  lunch  ")))
    assert created.amount == 120.46 and created.note == "lunch"

    updated = run(ctrl.update(created.id, expense(200, Category.TRANSPORT)))
    assert updated.category == Category.TRANSPORT and updated.amount == 200

    assert run(ctrl.get(created.id)).id == created.id
    run(ctrl.delete(created.id))
    with pytest.raises(NotFoundError):
        run(ctrl.get(created.id))


def test_list_filters_by_month_and_category():
    ctrl = ExpenseController(FakeExpenseRepo())
    run(ctrl.create(expense(10, Category.FOOD, date(2026, 12, 1))))
    run(ctrl.create(expense(20, Category.HEALTH, date(2026, 12, 2))))
    run(ctrl.create(expense(30, Category.FOOD, date(2026, 11, 30))))
    assert len(run(ctrl.list("2026-12"))) == 2
    assert len(run(ctrl.list("2026-12", "Food"))) == 1
    with pytest.raises(InvalidInputError):
        run(ctrl.list("12-2026"))


def test_update_missing_expense_raises():
    with pytest.raises(NotFoundError):
        run(ExpenseController(FakeExpenseRepo()).update("nope", expense()))


def test_amount_must_be_positive():
    with pytest.raises(ValueError):
        expense(0)


def test_budget_upsert_replaces_limit():
    ctrl = BudgetController(FakeBudgetRepo())
    run(ctrl.set_budget(BudgetIn(category=Category.FOOD, month="2026-12", limit=1000)))
    run(ctrl.set_budget(BudgetIn(category=Category.FOOD, month="2026-12", limit=1500)))
    budgets = run(ctrl.list("2026-12"))
    assert len(budgets) == 1 and budgets[0].limit == 1500


def test_summary_statuses_and_alert_order():
    e_repo, b_repo = FakeExpenseRepo(), FakeBudgetRepo()
    expenses, budgets = ExpenseController(e_repo), BudgetController(b_repo)
    for cat, limit in [(Category.FOOD, 1000), (Category.TRANSPORT, 500), (Category.HEALTH, 500)]:
        run(budgets.set_budget(BudgetIn(category=cat, month="2026-12", limit=limit)))
    run(expenses.create(expense(850, Category.FOOD)))        # 85%  -> warning
    run(expenses.create(expense(600, Category.TRANSPORT)))   # 120% -> exceeded
    run(expenses.create(expense(100, Category.HEALTH)))      # 20%  -> ok
    run(expenses.create(expense(75, Category.SHOPPING)))     # no budget

    summary = run(SummaryController(e_repo, b_repo).get_summary("2026-12"))
    by_cat = {c.category: c for c in summary.categories}
    assert by_cat[Category.FOOD].status == "warning"
    assert by_cat[Category.TRANSPORT].status == "exceeded"
    assert by_cat[Category.HEALTH].status == "ok"
    assert by_cat[Category.SHOPPING].status == "no_budget"
    assert summary.total_spent == 1625 and summary.total_budget == 2000
    assert [a.level for a in summary.alerts] == ["exceeded", "warning"]
