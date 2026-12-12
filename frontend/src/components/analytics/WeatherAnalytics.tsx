import { useEffect, useMemo, useState } from "react";

type WeatherRow = {
  grid_id: string;
  date: string;
  temp_mean_c: number;
  temp_max_c: number;
  temp_min_c: number;
  wind_speed_mean_ms: number;
  wind_speed_max_ms: number;
  soil_moisture_mean: number;
  precip_mm: number;
  solar_radiation_mj_m2: number;
};

type MetricKey = "temperature" | "wind" | "soil" | "rain" | "solar";

const metricInfo: Record<MetricKey, { title: string; unit: string; description: string }> = {
  temperature: { title: "Temperature", unit: "°C", description: "Daily thermal conditions" },
  wind: { title: "Wind Speed", unit: "m/s", description: "Atmospheric wind movement" },
  soil: { title: "Soil Moisture", unit: "m³/m³", description: "Volumetric soil water content" },
  rain: { title: "Precipitation", unit: "mm", description: "Daily rainfall per grid cell" },
  solar: { title: "Solar Radiation", unit: "MJ/m²", description: "Daily incoming solar energy" },
};

export default function WeatherAnalytics() {
  const [data, setData] = useState<WeatherRow[]>([]);
  const [error, setError] = useState("");
  const [selectedMetric, setSelectedMetric] = useState<MetricKey>("temperature");
  const [selectedGrid, setSelectedGrid] = useState("ALL");
  const [period, setPeriod] = useState("27");
  const [selectedDate, setSelectedDate] = useState("");

  useEffect(() => {
    fetch("/data/uttarakhand_10km_daily_weather_2023_02.csv")
      .then((response) => {
        if (!response.ok) throw new Error("Weather data unavailable");
        return response.text();
      })
      .then((csv) => {
        const lines = csv.trim().split(/\r?\n/);
        const headers = lines[0].split(",");

        const records = lines.slice(1).map((line) => {
          const values = line.split(",");
          const row = Object.fromEntries(
            headers.map((header, index) => [header, values[index]])
          );

          return {
            grid_id: row.grid_id,
            date: row.date,
            temp_mean_c: Number(row.temp_mean_c),
            temp_max_c: Number(row.temp_max_c),
            temp_min_c: Number(row.temp_min_c),
            wind_speed_mean_ms: Number(row.wind_speed_mean_ms),
            wind_speed_max_ms: Number(row.wind_speed_max_ms),
            soil_moisture_mean: Number(row.soil_moisture_mean),
            precip_mm: Number(row.precip_mm),
            solar_radiation_mj_m2: Number(row.solar_radiation_mj_m2),
          } as WeatherRow;
        }).filter((row) => row.date && Number.isFinite(row.temp_mean_c));

        setData(records);
        if (records.length) setSelectedDate(records[0].date);
      })
      .catch((err) => setError(err.message));
  }, []);

  const grids = useMemo(
    () => [...new Set(data.map((item) => item.grid_id))].sort(),
    [data]
  );

  const filteredData = useMemo(
    () => selectedGrid === "ALL"
      ? data
      : data.filter((item) => item.grid_id === selectedGrid),
    [data, selectedGrid]
  );

  const daily = useMemo(() => {
    const grouped = new Map<string, WeatherRow[]>();

    filteredData.forEach((item) => {
      const rows = grouped.get(item.date) || [];
      rows.push(item);
      grouped.set(item.date, rows);
    });

    return Array.from(grouped.entries())
      .map(([date, rows]) => {
        const average = (key: keyof WeatherRow) =>
          rows.reduce((sum, row) => sum + Number(row[key]), 0) / rows.length;

        return {
          date,
          temperature: average("temp_mean_c"),
          tempMin: average("temp_min_c"),
          tempMax: average("temp_max_c"),
          wind: average("wind_speed_mean_ms"),
          windMax: average("wind_speed_max_ms"),
          soil: average("soil_moisture_mean"),
          rain: average("precip_mm"),
          solar: average("solar_radiation_mj_m2"),
        };
      })
      .sort((a, b) => a.date.localeCompare(b.date));
  }, [filteredData]);

  const visibleDaily = useMemo(
    () => daily.slice(-Number(period)),
    [daily, period]
  );

  const averages = useMemo(() => {
    if (!visibleDaily.length) return null;
    const average = (key: MetricKey) =>
      visibleDaily.reduce((sum, item) => sum + item[key], 0) / visibleDaily.length;

    return {
      temperature: average("temperature"),
      wind: average("wind"),
      soil: average("soil"),
      rain: average("rain"),
      solar: average("solar"),
    };
  }, [visibleDaily]);

  const selectedReading = visibleDaily.find((item) => item.date === selectedDate)
    || visibleDaily[visibleDaily.length - 1];

  if (error) return <div className="analytics-error">Weather error: {error}</div>;
  if (!averages || !selectedReading) {
    return <div className="analytics-loading">Loading weather intelligence...</div>;
  }

  const metrics: MetricKey[] = ["temperature", "wind", "soil", "rain", "solar"];

  const chartValues = visibleDaily.map((item) => item[selectedMetric]);
  const chartMax = Math.max(...chartValues, 0.001);

  const currentValue = selectedReading[selectedMetric];
  const metric = metricInfo[selectedMetric];

  const comparison = selectedMetric === "temperature"
    ? { low: selectedReading.tempMin, high: selectedReading.tempMax, label: "Daily min / max" }
    : selectedMetric === "wind"
      ? { low: selectedReading.wind, high: selectedReading.windMax, label: "Mean / maximum" }
      : null;

  return (
    <section className="weather-section">
      <div className="section-heading">
        <div>
          <h2>Weather Intelligence</h2>
          <p>Explore environmental conditions across Uttarakhand</p>
        </div>
        <span className="prototype-tag">● FEB 2023 DATA</span>
      </div>

      <div className="weather-controls">
        <div className="weather-filter">
          <label htmlFor="weather-grid">SPATIAL FILTER</label>
          <select
            id="weather-grid"
            value={selectedGrid}
            onChange={(event) => {
              setSelectedGrid(event.target.value);
              setSelectedDate("");
            }}
          >
            <option value="ALL">All 614 grid cells</option>
            {grids.map((grid) => <option key={grid} value={grid}>{grid}</option>)}
          </select>
        </div>

        <div className="weather-period">
          <span>TIME WINDOW</span>
          <div>
            {["7", "14", "27"].map((days) => (
              <button
                key={days}
                className={period === days ? "active" : ""}
                onClick={() => {
                  setPeriod(days);
                  setSelectedDate("");
                }}
              >
                {days === "27" ? "All days" : `${days}D`}
              </button>
            ))}
          </div>
        </div>
      </div>

      <div className="weather-summary">
        <div className="weather-info">
          <span>GRID-DAY RECORDS</span>
          <strong>{filteredData.length.toLocaleString("en-IN")}</strong>
          <small>{grids.length} available grids · {daily.length} dates</small>
        </div>
        <div className="weather-info">
          <span>AVERAGE TEMPERATURE</span>
          <strong>{averages.temperature.toFixed(2)}°C</strong>
          <small>Selected time window</small>
        </div>
        <div className="weather-info">
          <span>AVERAGE WIND SPEED</span>
          <strong>{averages.wind.toFixed(2)} m/s</strong>
          <small>Selected time window</small>
        </div>
      </div>

      <div className="weather-metric-selector">
        {metrics.map((key) => (
          <button
            key={key}
            className={`weather-metric-card ${key} ${selectedMetric === key ? "selected" : ""}`}
            onClick={() => setSelectedMetric(key)}
          >
            <span>{metricInfo[key].title}</span>
            <strong>{averages[key].toFixed(2)} <small>{metricInfo[key].unit}</small></strong>
            <small>{metricInfo[key].description}</small>
          </button>
        ))}
      </div>

      <div className={`panel weather-interactive-panel ${selectedMetric}`}>
        <div className="panel-heading">
          <div>
            <h3>{metric.title} Explorer</h3>
            <p>{metric.description} · {selectedGrid === "ALL" ? "All grids" : selectedGrid}</p>
          </div>
          <span className="prototype-tag">INTERACTIVE</span>
        </div>

        <div className="weather-detail-value">
          <div>
            <span>SELECTED DATE READING</span>
            <strong>{currentValue.toFixed(2)} <small>{metric.unit}</small></strong>
            <p>{selectedReading.date}</p>
          </div>

          {comparison && (
            <div className="weather-comparison">
              <span>{comparison.label}</span>
              <strong>{comparison.low.toFixed(2)} / {comparison.high.toFixed(2)}</strong>
              <small>{metric.unit}</small>
            </div>
          )}
        </div>

        <div className="weather-interactive-chart">
          {visibleDaily.map((item) => {
            const value = item[selectedMetric];
            const isSelected = selectedDate === item.date;

            return (
              <button
                key={item.date}
                className={`weather-interactive-bar ${isSelected ? "selected" : ""}`}
                style={{ height: `${Math.max(3, (value / chartMax) * 100)}%` }}
                title={`${item.date}: ${value.toFixed(2)} ${metric.unit}`}
                onClick={() => setSelectedDate(item.date)}
                aria-label={`${item.date}, ${value.toFixed(2)} ${metric.unit}`}
              />
            );
          })}
        </div>

        <div className="weather-chart-axis">
          <span>{visibleDaily[0].date}</span>
          <span>Click any bar to inspect that day</span>
          <span>{visibleDaily[visibleDaily.length - 1].date}</span>
        </div>
      </div>

      <p className="analytics-note">
        Values are spatial averages of grid-level ERA5-Land observations.
        February 2023 prototype only. Historical weather data, not live forecasts
        or fire-risk predictions.
      </p>
    </section>
  );
}
