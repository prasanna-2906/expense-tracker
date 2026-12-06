import { Cell, Legend, Pie, PieChart, ResponsiveContainer, Tooltip } from "recharts";
import { CATEGORY_COLORS } from "../utils/constants.js";
import { formatCurrency } from "../utils/format.js";

export default function CategoryChart({ categories }) {
  const data = categories.filter((c) => c.spent > 0).map((c) => ({ name: c.category, value: c.spent }));
  if (!data.length) return null;
  return (
    <div className="chart" aria-label="Spending by category">
      <ResponsiveContainer width="100%" height={280}>
        <PieChart>
          <Pie data={data} dataKey="value" nameKey="name" innerRadius={62} outerRadius={104} paddingAngle={2}>
            {data.map((d) => (
              <Cell key={d.name} fill={CATEGORY_COLORS[d.name]} stroke="none" />
            ))}
          </Pie>
          <Tooltip formatter={(v) => formatCurrency(v)} />
          <Legend />
        </PieChart>
      </ResponsiveContainer>
    </div>
  );
}
