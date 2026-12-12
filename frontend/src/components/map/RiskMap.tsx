import { useEffect, useRef } from "react";
import * as maplibregl from "maplibre-gl";
import { setWorkerUrl } from "maplibre-gl";
import workerUrl from "maplibre-gl/dist/maplibre-gl-worker.mjs?url";
setWorkerUrl(workerUrl);

type FireRecord = {
  grid_id: string;
  total_detections: string;
  unique_fire_days: string;
  mean_frp: string;
  max_frp: string;
  high_confidence_detections: string;
  tree_cover_detections: string;
};

function parseCSV(text: string): FireRecord[] {
  const lines = text.trim().split(/\r?\n/);
  const headers = lines[0].split(",");

  return lines.slice(1).map((line) => {
    const values = line.split(",");
    return Object.fromEntries(
      headers.map((header, index) => [header, values[index]])
    ) as FireRecord;
  });
}

export default function RiskMap() {
  const mapContainer = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (!mapContainer.current) return;

    const map = new maplibregl.Map({
      container: mapContainer.current,
      style: "https://basemaps.cartocdn.com/gl/dark-matter-gl-style/style.json",
      center: [79.2, 30.1],
      zoom: 7,
      attributionControl: false,
    });

    map.addControl(new maplibregl.NavigationControl(), "top-right");

    map.on("load", async () => {
      try {
        const [gridResponse, boundaryResponse, csvResponse] = await Promise.all([
          fetch("/data/uttarakhand_10km_grid.geojson"),
          fetch("/data/uttarakhand_boundary.geojson"),
          fetch("/data/uttarakhand_grid_fire_summary.csv"),
        ]);

        if (!gridResponse.ok || !boundaryResponse.ok || !csvResponse.ok) {
          throw new Error("Could not load map or fire data.");
        }

        const grid = await gridResponse.json();
        const boundary = await boundaryResponse.json();
        const records = parseCSV(await csvResponse.text());

        const fireLookup = new Map(
          records.map((record) => [record.grid_id, record])
        );

        grid.features = grid.features.map((feature: any) => {
          const fire = fireLookup.get(feature.properties.grid_id);

          return {
            ...feature,
            properties: {
              ...feature.properties,
              total_detections: Number(fire?.total_detections ?? 0),
              unique_fire_days: Number(fire?.unique_fire_days ?? 0),
              mean_frp: Number(fire?.mean_frp ?? 0),
              max_frp: Number(fire?.max_frp ?? 0),
              high_confidence_detections: Number(
                fire?.high_confidence_detections ?? 0
              ),
              tree_cover_detections: Number(
                fire?.tree_cover_detections ?? 0
              ),
            },
          };
        });

        map.addSource("uttarakhand-boundary", {
          type: "geojson",
          data: boundary,
        });

        map.addLayer({
          id: "boundary-fill",
          type: "fill",
          source: "uttarakhand-boundary",
          paint: { "fill-color": "#43b581", "fill-opacity": 0.06 },
        });

        map.addLayer({
          id: "boundary-outline",
          type: "line",
          source: "uttarakhand-boundary",
          paint: { "line-color": "#62dfa0", "line-width": 2.5 },
        });

        map.addSource("fire-grid", { type: "geojson", data: grid });

        map.addLayer({
          id: "grid-fill",
          type: "fill",
          source: "fire-grid",
          paint: {
            "fill-color": [
              "interpolate",
              ["linear"],
              ["get", "total_detections"],
              0, "#243b35",
              50, "#28765a",
              150, "#d49b3d",
              250, "#e56b45",
            ],
            "fill-opacity": 0.58,
          },
        });

        map.addLayer({
          id: "grid-outline",
          type: "line",
          source: "fire-grid",
          paint: {
            "line-color": "#9bd9b5",
            "line-width": 0.7,
            "line-opacity": 0.55,
          },
        });

        map.on("click", "grid-fill", (event) => {
          const feature = event.features?.[0];
          if (!feature) return;

          const p = feature.properties ?? {};

          const popup = document.createElement("div");
          popup.innerHTML = `
            <div style="min-width:190px">
              <strong style="font-size:15px;color:#62dfa0">
                ${String(p.grid_id ?? "Unknown")}
              </strong>
              <hr style="border-color:#355545">
              <p>Satellite detections: <b>${Number(p.total_detections)}</b></p>
              <p>Unique fire days: <b>${Number(p.unique_fire_days)}</b></p>
              <p>Mean FRP: <b>${Number(p.mean_frp).toFixed(2)} MW</b></p>
              <p>Maximum FRP: <b>${Number(p.max_frp).toFixed(2)} MW</b></p>
              <p>High confidence: <b>${Number(p.high_confidence_detections)}</b></p>
              <p>Tree-cover detections: <b>${Number(p.tree_cover_detections)}</b></p>
            </div>
          `;

          new maplibregl.Popup()
            .setLngLat(event.lngLat)
            .setDOMContent(popup)
            .addTo(map);
        });

        map.on("mouseenter", "grid-fill", () => {
          map.getCanvas().style.cursor = "pointer";
        });

        map.on("mouseleave", "grid-fill", () => {
          map.getCanvas().style.cursor = "";
        });

      } catch (error) {
        console.error("Map data error:", error);
      }
    });

    return () => map.remove();
  }, []);

  return <div ref={mapContainer} className="risk-map" />;
}



