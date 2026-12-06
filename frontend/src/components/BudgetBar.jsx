import { formatCurrency } from "../utils/format.js";

const LABELS = { ok: "On track", warning: "Close to limit", exceeded: "Over budget", no_budget: "No budget set" };

// The tick at 80% marks where the warning alert starts.
export default function BudgetBar({ row }) {
  const { category, spent, limit, percent, status } = row;
  const width = Math.min(percent ?? 0, 100);
  return (
    <li className="bar-row">
      <div className="bar-row__head">
        <span className="bar-row__name">{category}</span>
        <span className={`pill pill--${status}`}>{LABELS[status]}</span>
      </div>
      {limit ? (
        <div
          className="bar"
          role="progressbar"
          aria-valuenow={Math.round(percent)}
          aria-valuemin={0}
          aria-valuemax={100}
          aria-label={`${category} budget used`}
        >
          <div className={`bar__fill bar__fill--${status}`} style={{ width: `${width}%` }} />
          <span className="bar__tick" />
        </div>
      ) : null}
      <p className="bar-row__meta">
        {formatCurrency(spent)}
        {limit ? ` of ${formatCurrency(limit)} (${percent}%)` : " spent"}
      </p>
    </li>
  );
}
