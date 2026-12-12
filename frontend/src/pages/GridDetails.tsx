import { useEffect, useMemo, useState } from "react";
import {
  Activity,
  ArrowLeft,
  Database,
  Flame,
  Grid3X3,
  Search,
  Satellite,
  TreePine,
  Zap,
} from "lucide-react";

type FireGrid = {
  grid_id: string;
  total_detections: number;
  unique_fire_days: number;
  mean_frp: number;
  max_frp: number;
  tree_cover_detections: number;
};

export default function GridDetails() {
  const [data, setData] = useState<FireGrid[]>([]);
  const [selectedGrid, setSelectedGrid] = useState("ALL");
  const [search, setSearch] = useState("");
  const [error, setError] = useState("");

  useEffect(() => {
    fetch("/data/uttarakhand_grid_fire_summary.csv")
      .then((response) => {
        if (!response.ok) throw new Error("Unable to load grid data");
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

  const filteredData = useMemo(() => {
    return data
      .filter((grid) =>
        grid.grid_id.toLowerCase().includes(search.toLowerCase())
      )
      .filter((grid) =>
        selectedGrid === "ALL" || grid.grid_id === selectedGrid
      )
      .sort((a, b) => b.total_detections - a.total_detections);
  }, [data, search, selectedGrid]);

  const selected = filteredData.length === 1 ? filteredData[0] : null;

  const totalDetections = data.reduce(
    (sum, grid) => sum + grid.total_detections,
    0
  );

  const totalTreeDetections = data.reduce(
    (sum, grid) => sum + grid.tree_cover_detections,
    0
  );

  const highestGrid = [...data].sort(
    (a, b) => b.total_detections - a.total_detections
  )[0];

  if (error) return <div className="analytics-error">{error}</div>;

  if (!data.length) {
    return <div className="analytics-loading">Loading grid details...</div>;
  }

  return (
    <div className="grid-page">
      <section className="welcome grid-hero">
        <div className="grid-hero-content">
          <div className="eyebrow">
            <Activity size={14} />
            SPATIAL DATA EXPLORER
          </div>

          <h1>
            Every grid tells <span>a story.</span>
          </h1>

          <p>
            Investigate historical satellite observations and compare
            fire activity across individual Uttarakhand grid cells.
            Explore detection patterns, fire radiative power and
            tree-cover associations.
          </p>

          <div className="grid-hero-tags">
            <span><Grid3X3 size={13} /> 10 KM GRID SYSTEM</span>
            <span><Satellite size={13} /> VIIRS OBSERVATIONS</span>
            <span><Database size={13} /> HISTORICAL RECORDS</span>
          </div>
        </div>

        <div className="hero-symbol grid-hero-symbol">
          <div className="grid-orbit grid-orbit-one" />
          <div className="grid-orbit grid-orbit-two" />
          <Grid3X3 size={65} strokeWidth={1.1} />
        </div>
      </section>

      <div className="grid-overview-heading">
        <div>
          <div className="eyebrow">GRID INTELLIGENCE</div>
          <h2>Grid Explorer</h2>
          <p>Historical spatial activity across {data.length} grid cells.</p>
        </div>

        <span className="archive-tag">
          <span className="archive-indicator" />
          HISTORICAL DATA
        </span>
      </div>

      <div className="grid-overview-metrics">
        <div className="grid-overview-card">
          <div className="grid-overview-icon green">
            <Grid3X3 size={19} />
          </div>
          <span>Total grid cells</span>
          <strong>{data.length.toLocaleString("en-IN")}</strong>
          <small>Spatial coverage units</small>
        </div>

        <div className="grid-overview-card">
          <div className="grid-overview-icon orange">
            <Flame size={19} />
          </div>
          <span>Satellite detections</span>
          <strong>{totalDetections.toLocaleString("en-IN")}</strong>
          <small>Aggregated grid records</small>
        </div>

        <div className="grid-overview-card">
          <div className="grid-overview-icon blue">
            <TreePine size={19} />
          </div>
          <span>Tree-cover detections</span>
          <strong>{totalTreeDetections.toLocaleString("en-IN")}</strong>
          <small>WorldCover class 10 association</small>
        </div>

        <div className="grid-overview-card">
          <div className="grid-overview-icon purple">
            <Zap size={19} />
          </div>
          <span>Highest historical activity</span>
          <strong>{highestGrid?.grid_id ?? "N/A"}</strong>
          <small>{highestGrid?.total_detections ?? 0} detections</small>
        </div>
      </div>

      <section className="panel grid-explorer grid-explorer-premium">
        <div className="grid-explorer-header">
          <div>
            <h3>Spatial Grid Database</h3>
            <p>Search, compare and inspect individual grid records.</p>
          </div>

          <span className="grid-record-count">
            <Database size={13} />
            {filteredData.length} RECORDS
          </span>
        </div>

        <div className="grid-filters grid-filters-premium">
          <div className="grid-search-wrap">
            <Search size={16} />
            <input
              className="grid-search"
              type="text"
              placeholder="Search by grid ID..."
              value={search}
              onChange={(event) => {
                setSearch(event.target.value);
                setSelectedGrid("ALL");
              }}
            />
          </div>

          <select
            className="grid-select"
            value={selectedGrid}
            onChange={(event) => setSelectedGrid(event.target.value)}
          >
            <option value="ALL">All grid cells</option>
            {data.map((grid) => (
              <option key={grid.grid_id} value={grid.grid_id}>
                {grid.grid_id}
              </option>
            ))}
          </select>
        </div>

        {selected ? (
          <div className="grid-profile grid-profile-premium">
            <div className="grid-profile-header">
              <div>
                <div className="eyebrow">SELECTED GRID PROFILE</div>
                <h3>{selected.grid_id}</h3>
                <p>Historical satellite observation summary</p>
              </div>

              <button
                className="grid-back-button"
                onClick={() => {
                  setSelectedGrid("ALL");
                  setSearch("");
                }}
              >
                <ArrowLeft size={14} />
                Back to all grids
              </button>
            </div>

            <div className="grid-profile-metrics">
              <div>
                <span><Flame size={13} /> Detections</span>
                <strong>{selected.total_detections.toLocaleString("en-IN")}</strong>
              </div>
              <div>
                <span><Activity size={13} /> Fire days</span>
                <strong>{selected.unique_fire_days}</strong>
              </div>
              <div>
                <span><Zap size={13} /> Mean FRP</span>
                <strong>{selected.mean_frp.toFixed(2)} MW</strong>
              </div>
              <div>
                <span><Zap size={13} /> Maximum FRP</span>
                <strong>{selected.max_frp.toFixed(2)} MW</strong>
              </div>
              <div>
                <span><TreePine size={13} /> Tree-cover detections</span>
                <strong>{selected.tree_cover_detections}</strong>
              </div>
              <div>
                <span><Activity size={13} /> Tree-cover share</span>
                <strong>
                  {selected.total_detections > 0
                    ? ((selected.tree_cover_detections / selected.total_detections) * 100).toFixed(1)
                    : "0.0"}%
                </strong>
              </div>
            </div>

            <div className="grid-profile-footnote">
              Tree-cover share is the proportion of satellite detections
              associated with WorldCover 2021 tree-cover class 10.
            </div>
          </div>
        ) : (
          <>
            <div className="grid-table-heading grid-table-heading-premium">
              <div>
                <h3>Historical activity comparison</h3>
                <p>Sorted by total satellite detections, highest first.</p>
              </div>
              <span>{filteredData.length} matching cells</span>
            </div>

            <div className="grid-table-wrap">
              <table className="grid-table grid-table-premium">
                <thead>
                  <tr>
                    <th>Grid ID</th>
                    <th>Detections</th>
                    <th>Fire days</th>
                    <th>Mean FRP</th>
                    <th>Max FRP</th>
                    <th>Tree cover</th>
                  </tr>
                </thead>
                <tbody>
                  {filteredData.map((grid, index) => (
                    <tr
                      key={grid.grid_id}
                      onClick={() => setSelectedGrid(grid.grid_id)}
                    >
                      <td>
                        <div className="grid-id-cell">
                          <span>{String(index + 1).padStart(2, "0")}</span>
                          <strong>{grid.grid_id}</strong>
                        </div>
                      </td>
                      <td>
                        <span className="grid-detection-value">
                          {grid.total_detections.toLocaleString("en-IN")}
                        </span>
                      </td>
                      <td>{grid.unique_fire_days}</td>
                      <td>{grid.mean_frp.toFixed(2)} MW</td>
                      <td>{grid.max_frp.toFixed(2)} MW</td>
                      <td>{grid.tree_cover_detections}</td>
                    </tr>
                  ))}
                </tbody>
              </table>

              {filteredData.length === 0 && (
                <p className="analytics-note">No matching grid found.</p>
              )}
            </div>

            <div className="grid-table-footer">
              <span>SELECT ANY ROW TO INSPECT GRID DETAILS</span>
              <span>VIIRS HISTORICAL RECORDS</span>
            </div>
          </>
        )}
      </section>

      <div className="grid-data-note">
        <Activity size={17} />
        <p>
          <strong>Data interpretation:</strong> Historical satellite
          detections are observational records, not confirmed fire
          incidents or future risk predictions. Tree-cover association
          uses ESA WorldCover 2021 class 10.
        </p>
      </div>
    </div>
  );
}
