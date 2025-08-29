import React, { createContext, useContext, useState } from "react";

const UserContext = createContext({ userId: "anonymous" });

export function UserProvider({ children }) {
  const [userId] = useState(() => {
    const stored = localStorage.getItem("user_id");
    if (stored) return stored;
    const generated = `user-${Math.random().toString(36).slice(2, 10)}`;
    localStorage.setItem("user_id", generated);
    return generated;
  });
  return (
    <UserContext.Provider value={{ userId }}>{children}</UserContext.Provider>
  );
}

export function useUser() {
  return useContext(UserContext);
}
