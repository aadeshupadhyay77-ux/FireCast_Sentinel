import { API_URL } from "../config";
import { useEffect, useState } from "react";
import {
  Activity,
  BrainCircuit,
  CheckCircle2,
  Clock3,
  CloudSun,
  Flame,
  Grid3X3,
  MapPinned,
  Satellite,
  ShieldCheck,
} from "lucide-react";

import RiskMap from "../components/map/RiskMap";
import FireAnalytics from "../components/analytics/FireAnalytics";
import WeatherAnalytics from "../components/analytics/WeatherAnalytics";

const metrics = [
  {
    label: "GRID CELLS",
    value: "614",
    description: "10 km spatial grid",
    icon: Grid3X3,
    color: "green",
  },
  {
    label: "SATELLITE DETECTIONS",
    value: "48,852",
    description: "Processed historical records",
    icon: Satellite,
    color: "orange",
  },
  {
    label: "WEATHER FEATURES",
    value: "09",
    description: "Environmental variables",
    icon: CloudSun,
    color: "blue",
  },
  {
    label: "ML MODEL",
    value: "Trained",
    description: "Experimental baseline deployed",
    icon: BrainCircuit,
    color: "purple",
  },
];

export default function Overview() {
  const [apiStatus, setApiStatus] = useState("Checking");

  useEffect(() => {
    let active = true;

    const checkAPI = async () => {
      try {
        const response = await fetch(`${API_URL}/api/health`);
        if (!response.ok) throw new Error("API unavailable");

        const data = await response.json();

        if (active) {
          setApiStatus(data.model_available ? "Online" : "Model unavailable");
        }
      } catch {
        if (active) setApiStatus("Offline");
      }
    };

    checkAPI();
    const interval = window.setInterval(checkAPI, 15000);

    return () => {
      active = false;
      window.clearInterval(interval);
    };
  }, []);

  const projectSteps = [
    { label: "Satellite fire data", status: "Ready", done: true },
    { label: "Land cover processing", status: "Ready", done: true },
    { label: "Spatial grid generation", status: "Ready", done: true },
    { label: "Weather data pipeline", status: "Completed", done: true },
    { label: "ML model training", status: "Completed", done: true },
    {
      label: "Prediction API",
      status: apiStatus,
      done: apiStatus === "Online",
    },
  ];

  return (
    <>
      <section className="welcome overview-hero">
        <div className="overview-hero-content">
          <div className="eyebrow">
            <Activity size={14} />
            FOREST FIRE INTELLIGENCE PLATFORM
          </div>

          <h1>
            Predict the risk.
            <br />
            <span>Protect the forests.</span>
          </h1>

          <p>
            Explore historical satellite fire detections, environmental
            conditions and experimental model outputs across Uttarakhand.
          </p>

          <div className="hero-tags">
            <span><MapPinned size={13} /> Uttarakhand, India</span>
            <span><ShieldCheck size={13} /> Research Prototype</span>
          </div>
        </div>

        <div className="hero-symbol">
          <ShieldCheck size={112} strokeWidth={1} />
          <span className="hero-orbit orbit-one" />
          <span className="hero-orbit orbit-two" />
        </div>
      </section>

      <div className="section-heading">
        <div>
          <h2>System Overview</h2>
          <p>Key indicators from the multi-year data and ML pipeline</p>
        </div>
        <span className="prototype-tag">
          <Activity size={13} /> EXPERIMENTAL ML MODE
        </span>
      </div>

      <div className="metrics-grid">
        {metrics.map((metric) => {
          const Icon = metric.icon;

          return (
            <div className={`metric-card overview-metric ${metric.color}`} key={metric.label}>
              <div className="metric-topline">
                <span className="metric-label">{metric.label}</span>
                <span className="metric-icon">
                  <Icon size={21} />
                </span>
              </div>

              <h2 className={metric.color === "purple" ? "pending" : ""}>
                {metric.value}
              </h2>

              <p>{metric.description}</p>
            </div>
          );
        })}
      </div>

      <div className="overview-map-section">
        <div className="section-heading">
          <div>
            <h2>Geospatial Intelligence</h2>
            <p>Explore the historical distribution of satellite detections</p>
          </div>
          <span className="archive-tag">
            <Satellite size={13} /> HISTORICAL DATA
          </span>
        </div>

        <div className="content-grid overview-content-grid">
          <div className="panel overview-map-panel">
            <div className="panel-heading">
              <div>
                <h3>Historical Fire Intelligence</h3>
                <p>10 km grid-level detection overview</p>
              </div>
              <span className="live-tag">
                <CheckCircle2 size={13} /> DATA READY
              </span>
            </div>

            <RiskMap />

            <div className="map-caption">
              <span><span className="caption-dot green-dot" /> Lower detections</span>
              <span><span className="caption-dot amber-dot" /> Moderate detections</span>
              <span><span className="caption-dot red-dot" /> Higher detections</span>
            </div>
          </div>

          <div className="panel overview-status-panel">
            <div className="panel-heading">
              <div>
                <h3>Pipeline Status</h3>
                <p>Current development progress</p>
              </div>
              <span className="status-count">06 MODULES</span>
            </div>

            <div className="status-list overview-status-list">
              {projectSteps.map((step) => (
                <div className="overview-status-item" key={step.label}>
                  <span className={step.done ? "status-icon completed" : "status-icon waiting"}>
                    {step.done ? <CheckCircle2 size={17} /> : <Clock3 size={17} />}
                  </span>

                  <span className="status-name">{step.label}</span>

                  <b className={step.done ? "status-ready" : "status-pending"}>
                    {step.status}
                  </b>
                </div>
              ))}
            </div>

            <div className="status-footer">
              <BrainCircuit size={17} />
              <div>
                <strong>
                  {apiStatus === "Online"
                    ? "Experimental prediction engine online"
                    : "Prediction service: " + apiStatus}
                </strong>
                <p>Logistic Regression baseline · Uncalibrated model score</p>
              </div>
            </div>
          </div>
        </div>
      </div>

      <div className="overview-data-note">
        <Flame size={17} />
        <p>
          <strong>Data interpretation:</strong> Map colors represent historical
          satellite detection counts, not predicted fire risk or confirmed
          forest-fire incidents. Model outputs are experimental and are not
          calibrated fire probabilities.
        </p>
      </div>

      <FireAnalytics />
      <WeatherAnalytics />

      <footer>
        FIRECAST SENTINEL <span>·</span> ENVIRONMENTAL INTELLIGENCE
        <span className="footer-right">BUILT FOR A SAFER TOMORROW</span>
      </footer>
    </>
  );
}
