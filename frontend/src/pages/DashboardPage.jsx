import { Link } from "react-router-dom";
import { useMonth } from "../context/MonthContext.jsx";
import { useApi } from "../hooks/useApi.js";
import { summaryService } from "../services/summaryService.js";
import { formatCurrency, formatMonth } from "../utils/format.js";
import AlertBanner from "../components/AlertBanner.jsx";
import BudgetBar from "../components/BudgetBar.jsx";
import CategoryChart from "../components/CategoryChart.jsx";
import StateMessage from "../components/StateMessage.jsx";

export default function DashboardPage() {
  const { month } = useMonth();
  const { data, loading, error, reload } = useApi(() => summaryService.get(month), [month]);

  return (
    <>
      <h1>{formatMonth(month)}</h1>
      <StateMessage loading={loading} error={error} onRetry={reload} />
      {data && (
        <>
          {data.alerts.length > 0 && (
            <section className="banners" aria-label="Budget alerts">
              {data.alerts.map((a) => <AlertBanner key={a.category} alert={a} />)}
            </section>
          )}

          <section className="totals">
            <div><p className="totals__label">Spent</p><p className="totals__value">{formatCurrency(data.total_spent)}</p></div>
            <div><p className="totals__label">Budgeted</p><p className="totals__value">{formatCurrency(data.total_budget)}</p></div>
            <div>
              <p className="totals__label">Left</p>
              <p className="totals__value">{data.total_budget ? formatCurrency(Math.max(data.total_budget - data.total_spent, 0)) : "–"}</p>
            </div>
          </section>

          {data.categories.length === 0 ? (
            <div className="empty">
              <p>No spending or budgets for this month yet.</p>
              <Link className="btn" to="/expenses">Add your first expense</Link>
            </div>
          ) : (
            <div className="grid">
              <section>
                <h2>Budgets</h2>
                <ul className="bars">{data.categories.map((row) => <BudgetBar key={row.category} row={row} />)}</ul>
              </section>
              <section>
                <h2>Where it went</h2>
                <CategoryChart categories={data.categories} />
              </section>
            </div>
          )}
        </>
      )}
    </>
  );
}
