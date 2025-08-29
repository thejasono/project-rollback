import React from "react";
import ReactDOM from "react-dom/client";
import { BrowserRouter, Routes, Route } from "react-router-dom";
import App from "./App.jsx";
import QuizPage from "./components/QuizPage.jsx";
import { UserProvider } from "./utils/user.jsx";
import ExplorationProgress from "./components/ExplorationProgress.jsx";
import "bootstrap/dist/css/bootstrap.min.css";
import "bootstrap/dist/js/bootstrap.bundle.min.js";
import "./theme.css";

ReactDOM.createRoot(document.getElementById("root")).render(
  <React.StrictMode>
    <UserProvider>
      <ExplorationProgress>
        <BrowserRouter>
          <Routes>
            <Route path="/" element={<App />} />
            <Route path="/quiz" element={<QuizPage />} />
          </Routes>
        </BrowserRouter>
      </ExplorationProgress>
    </UserProvider>
  </React.StrictMode>
);
