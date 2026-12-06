import { BrowserRouter } from "react-router-dom";
import { MonthProvider } from "./context/MonthContext.jsx";
import NavBar from "./components/NavBar.jsx";
import AppRoutes from "./routes/AppRoutes.jsx";

export default function App() {
  return (
    <BrowserRouter>
      <MonthProvider>
        <NavBar />
        <main className="page">
          <AppRoutes />
        </main>
      </MonthProvider>
    </BrowserRouter>
  );
}
