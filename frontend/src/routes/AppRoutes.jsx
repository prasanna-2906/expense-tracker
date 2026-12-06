import { Navigate, Route, Routes } from "react-router-dom";
import DashboardPage from "../pages/DashboardPage.jsx";
import ExpensesPage from "../pages/ExpensesPage.jsx";
import BudgetsPage from "../pages/BudgetsPage.jsx";

export default function AppRoutes() {
  return (
    <Routes>
      <Route path="/" element={<DashboardPage />} />
      <Route path="/expenses" element={<ExpensesPage />} />
      <Route path="/budgets" element={<BudgetsPage />} />
      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  );
}
