"""Pydantic schemas for expenses (request validation and response shape)."""
from datetime import date as date_type
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field, field_validator


class Category(str, Enum):
    FOOD = "Food"
    TRANSPORT = "Transport"
    HOUSING = "Housing"
    UTILITIES = "Utilities"
    HEALTH = "Health"
    ENTERTAINMENT = "Entertainment"
    SHOPPING = "Shopping"
    OTHER = "Other"


class ExpenseIn(BaseModel):
    amount: float = Field(gt=0, le=10_000_000, description="Amount spent, greater than zero")
    category: Category
    date: date_type
    note: Optional[str] = Field(default=None, max_length=200)

    @field_validator("amount")
    @classmethod
    def round_amount(cls, v: float) -> float:
        return round(v, 2)

    @field_validator("note")
    @classmethod
    def clean_note(cls, v: Optional[str]) -> Optional[str]:
        v = v.strip() if v else None
        return v or None


class ExpenseOut(ExpenseIn):
    id: str
