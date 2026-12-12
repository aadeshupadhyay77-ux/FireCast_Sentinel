import { NavLink } from "react-router-dom";
import {
  LayoutDashboard,
  Map,
  CloudSun,
  Grid3X3,
  BrainCircuit,
  Flame,
  ShieldCheck,
  Radar,
} from "lucide-react";

const navigation = [
  { label: "Overview", path: "/", icon: LayoutDashboard },
  { label: "Fire Risk Map", path: "/fire-map", icon: Map },
  { label: "Live Prediction", path: "/prediction", icon: Radar },
  { label: "Weather Analytics", path: "/weather", icon: CloudSun },
  { label: "Grid Details", path: "/grids", icon: Grid3X3 },
  { label: "Model Insights", path: "/model-insights", icon: BrainCircuit },
];

export default function Sidebar() {
  return (
    <aside className="sidebar">
      <div className="brand">
        <div className="brand-icon">
          <Flame size={23} />
        </div>
        <div>
          <h2>FireCast</h2>
          <span>SENTINEL</span>
        </div>
      </div>

      <div className="nav-label">WORKSPACE</div>

      <nav className="sidebar-nav">
        {navigation.map(({ label, path, icon: Icon }) => (
          <NavLink
            key={path}
            to={path}
            end={path === "/"}
            className={({ isActive }) =>
              `nav-item ${isActive ? "active" : ""}`
            }
          >
            <Icon size={18} strokeWidth={1.8} />
            <span>{label}</span>
          </NavLink>
        ))}
      </nav>

      <div className="sidebar-bottom">
        <div className="status-dot" />
        <span>Data pipeline configured</span>
        <small>v1.0.0</small>
      </div>
    </aside>
  );
}
