import { useState } from "react";
import { useMonth } from "../context/MonthContext.jsx";
import { useApi } from "../hooks/useApi.js";
import { expenseService } from "../services/expenseService.js";
import { CATEGORIES } from "../utils/constants.js";
import { formatMonth } from "../utils/format.js";
import ExpenseForm from "../components/ExpenseForm.jsx";
import ExpenseList from "../components/ExpenseList.jsx";
import Modal from "../components/Modal.jsx";
import StateMessage from "../components/StateMessage.jsx";

export default function ExpensesPage() {
  const { month } = useMonth();
  const [category, setCategory] = useState("");
  const [editing, setEditing] = useState(null);
  const [actionError, setActionError] = useState("");

  const { data, loading, error, reload } = useApi(
    () => expenseService.list({ month, category: category || undefined }),
    [month, category]
  );

  async function handleSave(values) {
    if (editing?.id) await expenseService.update(editing.id, values);
    else await expenseService.create(values);
    setEditing(null);
    reload();
  }

  async function handleDelete(expense) {
    if (!window.confirm(`Delete this ${expense.category} expense?`)) return;
    try {
      setActionError("");
      await expenseService.remove(expense.id);
      reload();
    } catch (err) {
      setActionError(err.message);
    }
  }

  return (
    <>
      <div className="page__head">
        <h1>Expenses in {formatMonth(month)}</h1>
        <button className="btn" onClick={() => setEditing({})}>Add expense</button>
      </div>

      <label className="filter">
        Category
        <select value={category} onChange={(e) => setCategory(e.target.value)}>
          <option value="">All categories</option>
          {CATEGORIES.map((c) => <option key={c}>{c}</option>)}
        </select>
      </label>

      {actionError && <p className="form__error" role="alert">{actionError}</p>}
      <StateMessage loading={loading} error={error} onRetry={reload} />
      {data && data.length === 0 && (
        <div className="empty"><p>No expenses match. Add one to start tracking this month.</p></div>
      )}
      {data && data.length > 0 && <ExpenseList expenses={data} onEdit={setEditing} onDelete={handleDelete} />}

      {editing && (
        <Modal title={editing.id ? "Edit expense" : "Add expense"} onClose={() => setEditing(null)}>
          <ExpenseForm initial={editing.id ? editing : null} defaultMonth={month} onSubmit={handleSave} onCancel={() => setEditing(null)} />
        </Modal>
      )}
    </>
  );
}
