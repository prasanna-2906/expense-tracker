import { useMonth } from "../context/MonthContext.jsx";

export default function MonthPicker() {
  const { month, setMonth } = useMonth();
  return (
    <label className="month-picker">
      <span className="sr-only">Month</span>
      <input type="month" value={month} onChange={(e) => e.target.value && setMonth(e.target.value)} />
    </label>
  );
}
