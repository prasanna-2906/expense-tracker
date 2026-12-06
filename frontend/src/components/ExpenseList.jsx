import { formatCurrency, formatDate } from "../utils/format.js";
import { CATEGORY_COLORS } from "../utils/constants.js";

export default function ExpenseList({ expenses, onEdit, onDelete }) {
  return (
    <ul className="expenses">
      {expenses.map((e) => (
        <li key={e.id} className="expense">
          <span className="expense__dot" style={{ background: CATEGORY_COLORS[e.category] }} aria-hidden="true" />
          <div className="expense__main">
            <p className="expense__title">{e.note || e.category}</p>
            <p className="expense__meta">{e.category} · {formatDate(e.date)}</p>
          </div>
          <p className="expense__amount">{formatCurrency(e.amount)}</p>
          <div className="expense__actions">
            <button className="btn btn--ghost btn--sm" onClick={() => onEdit(e)}>Edit</button>
            <button className="btn btn--ghost btn--sm btn--danger" onClick={() => onDelete(e)}>Delete</button>
          </div>
        </li>
      ))}
    </ul>
  );
}
