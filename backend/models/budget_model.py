"""Pydantic schemas for budgets and the monthly summary."""
from typing import Optional

from pydantic import BaseModel, Field, field_validator

from models.expense_model import Category


class BudgetIn(BaseModel):
    category: Category
    month: str = Field(pattern=r"^\d{4}-(0[1-9]|1[0-2])$", description="YYYY-MM")
    limit: float = Field(gt=0, le=100_000_000)

    @field_validator("limit")
    @classmethod
    def round_limit(cls, v: float) -> float:
        return round(v, 2)


class BudgetOut(BudgetIn):
    id: str


class CategorySummary(BaseModel):
    category: Category
    spent: float
    limit: Optional[float] = None
    percent: Optional[float] = None
    status: str  # ok | warning | exceeded | no_budget


class Alert(BaseModel):
    category: Category
    level: str  # warning | exceeded
    message: str


class MonthlySummary(BaseModel):
    month: str
    total_spent: float
    total_budget: float
    categories: list[CategorySummary]
    alerts: list[Alert]
