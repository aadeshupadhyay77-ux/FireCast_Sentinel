import {
  Activity,
  CloudRain,
  CloudSun,
  Droplets,
  Thermometer,
  Wind,
} from "lucide-react";

import WeatherAnalytics from "../components/analytics/WeatherAnalytics";

export default function WeatherPage() {
  return (
    <div className="weather-page">
      <section className="welcome weather-hero">
        <div className="weather-hero-content">
          <div className="eyebrow">
            <Activity size={14} />
            ENVIRONMENTAL INTELLIGENCE
          </div>

          <h1>
            Understand the <span>atmosphere.</span>
          </h1>

          <p>
            Explore atmospheric and land-surface conditions across
            Uttarakhand. Investigate how temperature, wind, soil
            moisture, precipitation and solar radiation vary
            across the spatial grid.
          </p>

          <div className="weather-hero-tags">
            <span><Thermometer size={14} /> TEMPERATURE</span>
            <span><Wind size={14} /> WIND PATTERNS</span>
            <span><Droplets size={14} /> SOIL & RAINFALL</span>
          </div>
        </div>

        <div className="hero-symbol weather-hero-symbol">
          <div className="weather-orbit weather-orbit-one" />
          <div className="weather-orbit weather-orbit-two" />
          <CloudSun size={68} strokeWidth={1.1} />
        </div>
      </section>

      <div className="weather-section-heading">
        <div>
          <div className="eyebrow">ATMOSPHERIC MONITORING</div>
          <h2>Weather Analytics</h2>
          <p>
            Explore ERA5-Land environmental observations across
            Uttarakhand's 10 km grid.
          </p>
        </div>

        <span className="weather-prototype-tag">
          <span />
          FEBRUARY 2023 PROTOTYPE
        </span>
      </div>

      <WeatherAnalytics />

      <div className="weather-data-note">
        <div className="weather-note-icon">
          <CloudRain size={19} />
        </div>
        <div>
          <strong>Dataset coverage & interpretation</strong>
          <p>
            The current frontend visualization uses the February 2023
            prototype dataset, covering 614 grid cells and 27 dates.
            Expanded multi-year weather coverage is part of the
            ongoing data pipeline.
          </p>
        </div>
      </div>

      <div className="weather-source-note">
        <Droplets size={15} />
        <span>
          ERA5-Land is a reanalysis dataset, not a network of
          direct ground-station measurements.
        </span>
      </div>
    </div>
  );
}
