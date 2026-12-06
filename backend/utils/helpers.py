"""Small, framework-independent helpers."""
import re
from datetime import datetime

from utils.errors import InvalidInputError

_MONTH_RE = re.compile(r"^\d{4}-(0[1-9]|1[0-2])$")


def validate_month(month: str) -> str:
    """Months are passed around as 'YYYY-MM'."""
    if not _MONTH_RE.match(month):
        raise InvalidInputError("Month must use the format YYYY-MM, for example 2026-12.")
    return month


def current_month() -> str:
    return datetime.now().strftime("%Y-%m")


def month_range(month: str) -> tuple[str, str]:
    """Inclusive ISO-date bounds. Dates are stored as 'YYYY-MM-DD' strings, so string compare works."""
    return f"{month}-01", f"{month}-31"
