import { createContext, useContext, useState } from "react";
import { currentMonth } from "../utils/format.js";

// The selected month is shared by every page, so switching pages keeps your place.
const MonthContext = createContext(null);

export function MonthProvider({ children }) {
  const [month, setMonth] = useState(currentMonth());
  return <MonthContext.Provider value={{ month, setMonth }}>{children}</MonthContext.Provider>;
}

export const useMonth = () => useContext(MonthContext);
