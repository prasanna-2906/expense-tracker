import { useState } from "react";
import { CATEGORIES } from "../utils/constants.js";

export default function BudgetForm({ month, onSave }) {
  const [category, setCategory] = useState(CATEGORIES[0]);
  const [limit, setLimit] = useState("");
  const [error, setError] = useState("");
  const [saving, setSaving] = useState(false);

  async function handleSubmit(e) {
    e.preventDefault();
    const value = Number(limit);
    if (!value || value <= 0) return setError("Enter a limit greater than zero.");
    setSaving(true);
    setError("");
    try {
      await onSave({ category, month, limit: value });
      setLimit("");
    } catch (err) {
      setError(err.message);
    } finally {
      setSaving(false);
    }
  }

  return (
    <form className="form form--inline" onSubmit={handleSubmit}>
      <label>
        Category
        <select value={category} onChange={(e) => setCategory(e.target.value)}>
          {CATEGORIES.map((c) => <option key={c}>{c}</option>)}
        </select>
      </label>
      <label>
        Monthly limit (₹)
        <input type="number" step="0.01" min="0" inputMode="decimal" value={limit} onChange={(e) => setLimit(e.target.value)} required />
      </label>
      <button type="submit" className="btn" disabled={saving}>{saving ? "Saving…" : "Set budget"}</button>
      {error && <p className="form__error" role="alert">{error}</p>}
    </form>
  );
}
