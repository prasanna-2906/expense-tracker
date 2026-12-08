import { useState } from "react";
import { CATEGORIES } from "../utils/constants.js";
import { todayISO } from "../utils/format.js";

export default function ExpenseForm({
  initial,
  defaultMonth,
  onSubmit,
  onCancel,
}) {
  const [values, setValues] = useState({
    amount: initial?.amount ?? "",
    category: initial?.category ?? CATEGORIES[0],
    date:
      initial?.date ??
      (defaultMonth && !todayISO().startsWith(defaultMonth)
        ? `${defaultMonth}-01`
        : todayISO()),
    note: initial?.note ?? "",
  });
  const [error, setError] = useState("");
  const [saving, setSaving] = useState(false);

  const set = (key) => (e) =>
    setValues((v) => ({ ...v, [key]: e.target.value }));

  async function handleSubmit(e) {
    e.preventDefault();
    const amount = Number(values.amount);
    if (!amount || amount <= 0)
      return setError("Enter an amount greater than zero.");
    setSaving(true);
    setError("");
    try {
      await onSubmit({ ...values, amount, note: values.note.trim() || null });
    } catch (err) {
      setError(err.message);
      setSaving(false);
    }
  }

  return (
    <form className="form" onSubmit={handleSubmit}>
      <label>
        Amount (₹)
        <input
          type="number"
          step="0.01"
          min="0"
          inputMode="decimal"
          value={values.amount}
          onChange={set("amount")}
          autoFocus
          required
        />
      </label>
      <label>
        Category
        <select value={values.category} onChange={set("category")}>
          {CATEGORIES.map((c) => (
            <option key={c}>{c}</option>
          ))}
        </select>
      </label>
      <label>
        Date
        <input
          type="date"
          value={values.date}
          onChange={set("date")}
          required
        />
      </label>
      <label>
        Note (optional)
        <input
          type="text"
          maxLength={200}
          value={values.note}
          onChange={set("note")}
          placeholder="Lunch with Mom"
        />
      </label>
      {error && (
        <p className="form__error" role="alert">
          {error}
        </p>
      )}
      <div className="form__actions">
        <button type="button" className="btn btn--ghost" onClick={onCancel}>
          Cancel
        </button>
        <button type="submit" className="btn" disabled={saving}>
          {saving ? "Saving…" : "Save expense"}
        </button>
      </div>
    </form>
  );
}
