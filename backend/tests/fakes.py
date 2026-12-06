"""In-memory stand-ins for the repositories, so business logic is tested without MongoDB."""
from itertools import count


class FakeExpenseRepo:
    def __init__(self):
        self.rows: dict[str, dict] = {}
        self._ids = count(1)

    async def insert(self, data):
        _id = str(next(self._ids))
        self.rows[_id] = {**data, "id": _id}
        return dict(self.rows[_id])

    async def find(self, month=None, category=None):
        out = [r for r in self.rows.values() if (not month or r["date"].startswith(month))
               and (not category or r["category"] == category)]
        return sorted(out, key=lambda r: r["date"], reverse=True)

    async def get(self, expense_id):
        return dict(self.rows[expense_id]) if expense_id in self.rows else None

    async def update(self, expense_id, data):
        if expense_id not in self.rows:
            return None
        self.rows[expense_id].update(data)
        return dict(self.rows[expense_id])

    async def delete(self, expense_id):
        return self.rows.pop(expense_id, None) is not None

    async def totals_by_category(self, month):
        totals: dict[str, float] = {}
        for r in self.rows.values():
            if r["date"].startswith(month):
                totals[r["category"]] = round(totals.get(r["category"], 0) + r["amount"], 2)
        return totals


class FakeBudgetRepo:
    def __init__(self):
        self.rows: dict[tuple, dict] = {}

    async def upsert(self, category, month, limit):
        row = self.rows.setdefault((category, month), {"id": f"{category}-{month}", "category": category, "month": month})
        row["limit"] = limit
        return dict(row)

    async def find_by_month(self, month):
        return [dict(r) for (_, m), r in self.rows.items() if m == month]

    async def delete(self, budget_id):
        for key, row in list(self.rows.items()):
            if row["id"] == budget_id:
                del self.rows[key]
                return True
        return False
