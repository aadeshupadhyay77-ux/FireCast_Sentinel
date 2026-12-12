import { useEffect, useState } from "react";

type FireGrid = {
  grid_id: string;
  total_detections: number;
  unique_fire_days: number;
  mean_frp: number;
  max_frp: number;
  tree_cover_detections: number;
};

export default function FireAnalytics() {
  const [data, setData] = useState<FireGrid[]>([]);
  const [error, setError] = useState("");

  useEffect(() => {
    fetch("/data/uttarakhand_grid_fire_summary.csv")
      .then((response) => {
        if (!response.ok) throw new Error("Fire data unavailable");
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
            total_detections: Number(row.total_detections),
            unique_fire_days: Number(row.unique_fire_days),
            mean_frp: Number(row.mean_frp),
            max_frp: Number(row.max_frp),
            tree_cover_detections: Number(row.tree_cover_detections),
          } as FireGrid;
        });

        setData(records);
      })
      .catch((err) => setError(err.message));
  }, []);

  const topGrids = [...data]
    .sort((a, b) => b.total_detections - a.total_detections)
    .slice(0, 10);

  const maxDetections = Math.max(
    ...topGrids.map((item) => item.total_detections),
    1
  );

  const maxFRP = Math.max(...topGrids.map((item) => item.max_frp), 1);

  const totalDetections = data.reduce(
    (sum, item) => sum + item.total_detections, 0
  );

  const totalFireDays = data.reduce(
    (sum, item) => sum + item.unique_fire_days, 0
  );

  if (error) {
    return <div className="analytics-error">Analytics error: {error}</div>;
  }

  if (!data.length) {
    return <div className="analytics-loading">Loading fire analytics...</div>;
  }

  return (
    <section className="analytics-section">
      <div className="section-heading analytics-title">
        <div>
          <h2>Historical Fire Analytics</h2>
          <p>Satellite detection intelligence across Uttarakhand grid cells</p>
        </div>
        <span className="live-tag">● HISTORICAL DATA</span>
      </div>

      <div className="analytics-summary">
        <div className="analytics-stat">
          <span>TOTAL DETECTIONS</span>
          <strong>{totalDetections.toLocaleString("en-IN")}</strong>
          <small>Across all grid cells</small>
        </div>
        <div className="analytics-stat">
          <span>GRID CELLS WITH RECORDS</span>
          <strong>{data.filter((item) => item.total_detections > 0).length}</strong>
          <small>Out of {data.length} cells</small>
        </div>
        <div className="analytics-stat">
          <span>SUM OF GRID FIRE DAYS</span>
          <strong>{totalFireDays.toLocaleString("en-IN")}</strong>
          <small>Grid-level fire days, not unique statewide dates</small>
        </div>
      </div>

      <div className="analytics-grid">
        <div className="panel analytics-panel">
          <div className="panel-heading">
            <div>
              <h3>Top 10 Fire-Affected Grids</h3>
              <p>Ranked by historical satellite detections</p>
            </div>
          </div>

          <div className="ranking-list">
            {topGrids.map((item, index) => (
              <div className="ranking-item" key={item.grid_id}>
                <div className="ranking-meta">
                  <span className="ranking-number">
                    {String(index + 1).padStart(2, "0")}
                  </span>
                  <strong>{item.grid_id}</strong>
                  <span className="ranking-value">
                    {item.total_detections}
                  </span>
                </div>
                <div className="bar-track">
                  <div
                    className="bar-fill"
                    style={{
                      width: `${(item.total_detections / maxDetections) * 100}%`,
                    }}
                  />
                </div>
                <div className="ranking-details">
                  {item.unique_fire_days} fire days · {item.tree_cover_detections} tree-cover detections
                </div>
              </div>
            ))}
          </div>
        </div>

        <div className="panel analytics-panel">
          <div className="panel-heading">
            <div>
              <h3>Fire Radiative Power</h3>
              <p>FRP comparison across top 10 grids · MW</p>
            </div>
          </div>

          <div className="frp-list">
            {topGrids.map((item) => (
              <div className="frp-item" key={item.grid_id}>
                <div className="frp-label">
                  <strong>{item.grid_id}</strong>
                  <span>{item.mean_frp.toFixed(2)} / {item.max_frp.toFixed(2)}</span>
                </div>
                <div className="frp-track">
                  <div
                    className="frp-mean"
                    style={{ width: `${(item.mean_frp / maxFRP) * 100}%` }}
                  />
                  <div
                    className="frp-max-marker"
                    style={{ left: `${(item.max_frp / maxFRP) * 100}%` }}
                  />
                </div>
              </div>
            ))}
            <div className="frp-legend">
              <span><i className="legend-mean" /> Mean FRP</span>
              <span><i className="legend-max" /> Maximum FRP</span>
            </div>
          </div>
        </div>
      </div>

      <p className="analytics-note">
        Historical satellite observations only. Detection counts are not
        confirmed fire incidents or future risk predictions. FRP is measured in MW.
      </p>
    </section>
  );
}
