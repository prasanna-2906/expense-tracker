import { useState } from "react";
import { useMonth } from "../context/MonthContext.jsx";
import { useApi } from "../hooks/useApi.js";
import { budgetService } from "../services/budgetService.js";
import { formatCurrency, formatMonth } from "../utils/format.js";
import BudgetForm from "../components/BudgetForm.jsx";
import StateMessage from "../components/StateMessage.jsx";

export default function BudgetsPage() {
  const { month } = useMonth();
  const [actionError, setActionError] = useState("");
  const { data, loading, error, reload } = useApi(() => budgetService.list(month), [month]);

  async function handleSave(values) {
    await budgetService.save(values);
    reload();
  }

  async function handleDelete(budget) {
    try {
      setActionError("");
      await budgetService.remove(budget.id);
      reload();
    } catch (err) {
      setActionError(err.message);
    }
  }

  return (
    <>
      <h1>Budgets for {formatMonth(month)}</h1>
      <p className="lede">Set a limit per category. You get a warning at 80% and an alert once you reach 100%. Saving a category again replaces its limit.</p>
      <BudgetForm month={month} onSave={handleSave} />

      {actionError && <p className="form__error" role="alert">{actionError}</p>}
      <StateMessage loading={loading} error={error} onRetry={reload} />
      {data && data.length === 0 && <div className="empty"><p>No budgets for this month yet.</p></div>}
      {data && data.length > 0 && (
        <ul className="expenses">
          {data.map((b) => (
            <li key={b.id} className="expense expense--budget">
              <div className="expense__main"><p className="expense__title">{b.category}</p></div>
              <p className="expense__amount">{formatCurrency(b.limit)}</p>
              <div className="expense__actions">
                <button className="btn btn--ghost btn--sm btn--danger" onClick={() => handleDelete(b)}>Remove</button>
              </div>
            </li>
          ))}
        </ul>
      )}
    </>
  );
}
