import api from "./api.js";

export const budgetService = {
  list: (month) => api.get("/budgets", { params: { month } }).then((r) => r.data),
  save: (data) => api.put("/budgets", data).then((r) => r.data),
  remove: (id) => api.delete(`/budgets/${id}`),
};
