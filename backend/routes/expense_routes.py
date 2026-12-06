"""Presentation edge of the API: HTTP in, HTTP out. No business logic here."""
from typing import Optional

from fastapi import APIRouter, Depends, Query, Response, status

from controllers.expense_controller import ExpenseController
from dependencies import get_expense_controller
from models.expense_model import Category, ExpenseIn, ExpenseOut

router = APIRouter(prefix="/api/expenses", tags=["Expenses"])


@router.post("", response_model=ExpenseOut, status_code=status.HTTP_201_CREATED)
async def create_expense(data: ExpenseIn, ctrl: ExpenseController = Depends(get_expense_controller)):
    return await ctrl.create(data)


@router.get("", response_model=list[ExpenseOut])
async def list_expenses(
    month: Optional[str] = Query(None, description="Filter by month, YYYY-MM"),
    category: Optional[Category] = Query(None),
    ctrl: ExpenseController = Depends(get_expense_controller),
):
    return await ctrl.list(month, category.value if category else None)


@router.get("/{expense_id}", response_model=ExpenseOut)
async def get_expense(expense_id: str, ctrl: ExpenseController = Depends(get_expense_controller)):
    return await ctrl.get(expense_id)


@router.put("/{expense_id}", response_model=ExpenseOut)
async def update_expense(
    expense_id: str, data: ExpenseIn, ctrl: ExpenseController = Depends(get_expense_controller)
):
    return await ctrl.update(expense_id, data)


@router.delete("/{expense_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_expense(expense_id: str, ctrl: ExpenseController = Depends(get_expense_controller)):
    await ctrl.delete(expense_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
