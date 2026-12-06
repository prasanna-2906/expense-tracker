import { NavLink } from "react-router-dom";
import MonthPicker from "./MonthPicker.jsx";

export default function NavBar() {
  return (
    <header className="nav">
      <div className="nav__inner">
        <span className="brand">BudgetPulse</span>
        <nav className="nav__links" aria-label="Main">
          <NavLink to="/" end>Overview</NavLink>
          <NavLink to="/expenses">Expenses</NavLink>
          <NavLink to="/budgets">Budgets</NavLink>
        </nav>
        <MonthPicker />
      </div>
    </header>
  );
}
