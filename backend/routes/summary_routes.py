from fastapi import APIRouter, Depends, Query

from controllers.summary_controller import SummaryController
from dependencies import get_summary_controller
from models.budget_model import MonthlySummary

router = APIRouter(prefix="/api/summary", tags=["Summary"])


@router.get("", response_model=MonthlySummary)
async def monthly_summary(
    month: str = Query(..., description="YYYY-MM"),
    ctrl: SummaryController = Depends(get_summary_controller),
):
    """Spending per category, budget status, and budget alerts for one month."""
    return await ctrl.get_summary(month)
