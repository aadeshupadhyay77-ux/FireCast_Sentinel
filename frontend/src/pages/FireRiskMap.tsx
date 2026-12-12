import {
  Activity,
  Flame,
  Info,
  MapPinned,
  Satellite,
  ShieldAlert,
} from "lucide-react";

import RiskMap from "../components/map/RiskMap";

export default function FireRiskMap() {
  return (
    <div className="fire-map-page">
      <section className="welcome fire-map-hero">
        <div className="fire-map-hero-content">
          <div className="eyebrow">
            <Activity size={14} />
            GEOSPATIAL INTELLIGENCE
          </div>

          <h1>
            Explore the <span>fire landscape.</span>
          </h1>

          <p>
            Investigate historical satellite fire detections across
            Uttarakhand's 10 km spatial grid. Explore spatial patterns
            and examine individual grid-level observations.
          </p>

          <div className="fire-map-tags">
            <span><Satellite size={13} /> VIIRS SATELLITE DATA</span>
            <span><MapPinned size={13} /> 10 KM GRID SYSTEM</span>
            <span><Flame size={13} /> HISTORICAL ANALYSIS</span>
          </div>
        </div>

        <div className="hero-symbol fire-map-symbol">
          <div className="fire-map-orbit orbit-one" />
          <div className="fire-map-orbit orbit-two" />
          <Satellite size={68} strokeWidth={1.1} />
        </div>
      </section>

      <div className="fire-map-section-heading">
        <div>
          <div className="eyebrow">SPATIAL EXPLORER</div>
          <h2>Historical Fire Detection Map</h2>
          <p>
            Select any grid cell to inspect its historical satellite observations.
          </p>
        </div>

        <span className="archive-tag">
          <span className="archive-indicator" />
          HISTORICAL DATA
        </span>
      </div>

      <section className="panel fire-map-container">
        <div className="fire-map-panel-header">
          <div className="fire-map-panel-title">
            <div className="fire-map-panel-icon">
              <MapPinned size={19} />
            </div>
            <div>
              <h3>Uttarakhand Spatial Grid</h3>
              <p>VIIRS observations · 10 km spatial resolution</p>
            </div>
          </div>

          <div className="fire-map-source">
            <Satellite size={14} />
            NASA FIRMS
          </div>
        </div>

        <div className="fire-map-canvas">
          <RiskMap />
        </div>

        <div className="fire-map-footer">
          <div>
            <span className="fire-map-footer-dot" />
            <span>Interactive grid visualization</span>
          </div>
          <span>Click a grid for details</span>
        </div>
      </section>

      <div className="fire-map-notice">
        <div className="fire-map-notice-icon">
          <Info size={18} />
        </div>
        <div>
          <strong>Understanding this map</strong>
          <p>
            Map colors represent historical satellite detection counts.
            These observations are not necessarily confirmed forest-fire
            incidents and do not represent predicted future fire risk.
            Satellite detections may also include agricultural and other
            thermal activity.
          </p>
        </div>
      </div>

      <div className="fire-map-method-note">
        <ShieldAlert size={15} />
        <span>
          Historical observations are intended for spatial exploration,
          not real-time emergency response.
        </span>
      </div>
    </div>
  );
}
