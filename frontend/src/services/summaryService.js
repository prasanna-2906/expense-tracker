import api from "./api.js";

export const summaryService = {
  get: (month) => api.get("/summary", { params: { month } }).then((r) => r.data),
};
