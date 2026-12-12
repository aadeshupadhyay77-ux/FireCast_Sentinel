import { Outlet, useLocation, useNavigate } from "react-router-dom";
import Sidebar from "./Sidebar";
import { useAuth } from "../../context/AuthContext";

const pageTitles: Record<string, string> = {
  "/": "Overview",
  "/fire-map": "Fire Risk Map",
  "/prediction": "Live Prediction",
  "/weather": "Weather Analytics",
  "/grids": "Grid Details",
  "/model-insights": "Model Insights",
};

export default function MainLayout() {
  const location = useLocation();
  const navigate = useNavigate();
  const { user, logout } = useAuth();

  const currentPage = pageTitles[location.pathname] ?? "Overview";

  function handleLogout() {
    logout();
    navigate("/login", { replace: true });
  }

  return (
    <div className="app">
      <Sidebar />

      <main className="main-content">
        <header className="topbar">
          <div>
            <span className="breadcrumb">WORKSPACE /</span>
            <span className="breadcrumb-current"> {currentPage}</span>
          </div>

          <div className="topbar-right">
            <span className="region-tag">?? Uttarakhand, India</span>

            <div
              style={{
                display: "flex",
                alignItems: "center",
                gap: "10px",
              }}
            >
              <div className="avatar" title={user?.name}>
                {user?.name?.charAt(0).toUpperCase() ?? "U"}
              </div>

              <span style={{ fontSize: "13px", color: "#d1ded6" }}>
                {user?.name}
              </span>

              <button
                onClick={handleLogout}
                style={{
                  padding: "8px 12px",
                  border: "1px solid #365044",
                  borderRadius: "8px",
                  background: "#182820",
                  color: "#34D399",
                  cursor: "pointer",
                  fontSize: "12px",
                }}
              >
                Logout
              </button>
            </div>
          </div>
        </header>

        <div className="dashboard page-transition">
          <Outlet />
        </div>
      </main>
    </div>
  );
}
