from fastapi import APIRouter, Depends, Query, Response, status

from controllers.budget_controller import BudgetController
from dependencies import get_budget_controller
from models.budget_model import BudgetIn, BudgetOut

router = APIRouter(prefix="/api/budgets", tags=["Budgets"])


@router.put("", response_model=BudgetOut)
async def set_budget(data: BudgetIn, ctrl: BudgetController = Depends(get_budget_controller)):
    """Create a budget, or update it if one exists for that category and month."""
    return await ctrl.set_budget(data)


@router.get("", response_model=list[BudgetOut])
async def list_budgets(
    month: str = Query(..., description="YYYY-MM"),
    ctrl: BudgetController = Depends(get_budget_controller),
):
    return await ctrl.list(month)


@router.delete("/{budget_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_budget(budget_id: str, ctrl: BudgetController = Depends(get_budget_controller)):
    await ctrl.delete(budget_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
