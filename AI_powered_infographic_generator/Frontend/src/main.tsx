import React from "react";
import ReactDOM from "react-dom/client";
import {
  BrowserRouter as Router,
  Routes,
  Route,
} from "react-router-dom";
import { HelmetProvider } from "react-helmet-async";
import Login from "./pages/loginPage";
import Register from "./pages/register";
import Dashboard from "./pages/dashboardPage";
import InfoGenerator from "./pages/infographicPage";
import TemplateEditorPage from "./pages/templateEditorPage";
import ProtectedRoute from "./components/protectedRoute";
import "./index.css";
import LandingPage from "./pages/landingPage";
import { PlatformNavigation } from "./components/PlatformNavigation";

ReactDOM.createRoot(document.getElementById("root")!).render(
  <React.StrictMode>
    <HelmetProvider>
      {" "}
      {/* Wrap the entire app */}
      <Router basename={import.meta.env.BASE_URL.replace(/\/$/, "")}>
        <Routes>
          <Route path="/" element={<><PlatformNavigation /><LandingPage /></>} />
          <Route path="/login" element={<><PlatformNavigation /><Login /></>} />
          <Route path="/register" element={<><PlatformNavigation /><Register /></>} />
          {/* Protected Routes */}

          <Route
            path="/dashboard"
            element={
              <ProtectedRoute>
                <Dashboard />
              </ProtectedRoute>
            }
          />
          <Route
            path="/infographicsgenerator"
            element={
              <ProtectedRoute>
                <InfoGenerator />
              </ProtectedRoute>
            }
          />
          <Route
            path="/template-editor"
            element={
              <ProtectedRoute>
                <TemplateEditorPage />
              </ProtectedRoute>
            }
          />
        </Routes>
      </Router>
    </HelmetProvider>
  </React.StrictMode>
);
