import axios from "axios";

const api = axios.create({ baseURL: import.meta.env.VITE_API_URL || "/api" });

api.interceptors.response.use(
  (res) => res,
  (err) => {
    const detail = err.response?.data?.detail;
    let message = "Something went wrong. Try again.";
    if (!err.response) message = "Cannot reach the server. Check that the backend is running.";
    else if (typeof detail === "string") message = detail;
    else if (Array.isArray(detail)) message = detail.map((d) => d.msg).join(". ");
    return Promise.reject(new Error(message));
  }
);

export default api;
