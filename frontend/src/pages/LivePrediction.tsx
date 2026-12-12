import { API_URL } from "../config";
import { useState, type FormEvent } from "react";
import { useAuth } from "../context/AuthContext";
import {
  Activity,
  AlertTriangle,
  BrainCircuit,
  CheckCircle2,
  CloudSun,
  Gauge,
  Loader2,
  Radar,
  ShieldAlert,
  Wind,
} from "lucide-react";

const fields = [
  { name: "temp_mean_c", label: "Mean Temperature", unit: "°C", value: "22" },
  { name: "temp_max_c", label: "Maximum Temperature", unit: "°C", value: "29" },
  { name: "temp_min_c", label: "Minimum Temperature", unit: "°C", value: "16" },
  { name: "dewpoint_mean_c", label: "Mean Dewpoint", unit: "°C", value: "12" },
  { name: "wind_speed_mean_ms", label: "Mean Wind Speed", unit: "m/s", value: "2.5" },
  { name: "wind_speed_max_ms", label: "Maximum Wind Speed", unit: "m/s", value: "5" },
  { name: "soil_moisture_mean", label: "Soil Moisture", unit: "m³/m³", value: "0.2" },
  { name: "precip_mm", label: "Precipitation", unit: "mm", value: "0" },
  { name: "solar_radiation_mj_m2", label: "Solar Radiation", unit: "MJ/m²", value: "18" },
] as const;

type PredictionResult = {
  experimental_score: number;
  risk_category: string;
  score_type: string;
  disclaimer: string;
};

export default function LivePrediction() {
  const { token } = useAuth();
  const [values, setValues] = useState<Record<string, string>>(
    Object.fromEntries(fields.map((field) => [field.name, field.value]))
  );
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [result, setResult] = useState<PredictionResult | null>(null);

  const handleChange = (name: string, value: string) => {
    setValues((previous) => ({ ...previous, [name]: value }));
  };

  const handleSubmit = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    setError("");
    setResult(null);

    const payload: Record<string, number> = {};

    for (const field of fields) {
      const value = values[field.name]?.trim();

      if (value === "" || !Number.isFinite(Number(value))) {
        setError(`Please enter a valid value for ${field.label}.`);
        return;
      }

      payload[field.name] = Number(value);
    }

    if (payload.wind_speed_mean_ms < 0 ||
        payload.wind_speed_max_ms < 0 ||
        payload.soil_moisture_mean < 0 ||
        payload.precip_mm < 0 ||
        payload.solar_radiation_mj_m2 < 0) {
      setError("Wind speed, soil moisture, precipitation and solar radiation cannot be negative.");
      return;
    }

    setLoading(true);

    try {
      const response = await fetch(`${API_URL}/api/predict`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Authorization: `Bearer ${token}`,
        },
        body: JSON.stringify(payload),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(
          typeof data.detail === "string"
            ? data.detail
            : "Prediction request failed. Check the input values."
        );
      }

      setResult(data.prediction);
    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : "Unable to connect to the prediction API."
      );
    } finally {
      setLoading(false);
    }
  };

  const categoryColor =
    result?.risk_category === "HIGH"
      ? "#F87171"
      : result?.risk_category === "MODERATE"
        ? "#FBBF24"
        : "#34D399";

  return (
    <div style={{ display: "grid", gap: 22 }}>
      <section className="welcome" style={{ padding: "30px", position: "relative", overflow: "hidden" }}>
        <div className="eyebrow"><Radar size={14} /> LIVE MACHINE LEARNING</div>
        <h1 style={{ marginTop: 12 }}>
          Fire Risk <span>Prediction.</span>
        </h1>
        <p style={{ maxWidth: 650 }}>
          Submit environmental conditions to the trained Logistic Regression
          baseline and receive an experimental next-day satellite detection score.
        </p>
        <div className="hero-tags" style={{ marginTop: 18 }}>
          <span><BrainCircuit size={14} /> Logistic Regression</span>
          <span><Activity size={14} /> 9 Weather Features</span>
          <span><ShieldAlert size={14} /> Experimental</span>
        </div>
      </section>

      <div className="section-heading">
        <div>
          <div className="eyebrow">ENVIRONMENTAL INPUT</div>
          <h2>Weather Conditions</h2>
          <p>Enter the reference day's weather measurements</p>
        </div>
        <span className="prototype-tag">MODEL INPUT</span>
      </div>

      <form onSubmit={handleSubmit} className="panel" style={{ padding: 24 }}>
        <div style={{
          display: "grid",
          gridTemplateColumns: "repeat(auto-fit, minmax(min(100%, 230px), 1fr))",
          gap: 20,
        }}>
          {fields.map((field, index) => (
            <label key={field.name} style={{ display: "grid", gap: 9 }}>
              <span style={{ fontSize: 13, fontWeight: 600, color: "#dce8e1" }}>
                {field.label}
              </span>
              <div style={{
                display: "flex",
                alignItems: "center",
                gap: 9,
                background: "#111d19",
                border: "1px solid #2a4037",
                borderRadius: 9,
                padding: "0 12px",
              }}>
                {index < 4
                  ? <CloudSun size={17} color="#60A5FA" />
                  : index < 6
                    ? <Wind size={17} color="#34D399" />
                    : <Gauge size={17} color="#FBBF24" />}
                <input
                  type="number"
                  step="any"
                  required
                  value={values[field.name]}
                  onChange={(event) => handleChange(field.name, event.target.value)}
                  style={{
                    width: "100%",
                    minWidth: 0,
                    padding: "13px 0",
                    background: "transparent",
                    border: "none",
                    outline: "none",
                    color: "#f1f5f2",
                    fontSize: 14,
                  }}
                />
                <span style={{ color: "#8fa49a", fontSize: 11, whiteSpace: "nowrap" }}>
                  {field.unit}
                </span>
              </div>
            </label>
          ))}
        </div>

        {error && (
          <div style={{
            marginTop: 20,
            padding: 13,
            borderRadius: 9,
            background: "rgba(248,113,113,0.10)",
            color: "#FCA5A5",
            display: "flex",
            gap: 9,
            alignItems: "center",
            fontSize: 13,
          }}>
            <AlertTriangle size={17} /> {error}
          </div>
        )}

        <div style={{
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center",
          flexWrap: "wrap",
          gap: 14,
          marginTop: 25,
          paddingTop: 20,
          borderTop: "1px solid #293b33",
        }}>
          <span style={{ color: "#91a69b", fontSize: 12 }}>
            <ShieldAlert size={14} style={{ verticalAlign: "middle", marginRight: 6 }} />
            All 9 model features are required.
          </span>
          <button
            type="submit"
            disabled={loading}
            style={{
              display: "inline-flex",
              alignItems: "center",
              justifyContent: "center",
              gap: 9,
              padding: "13px 23px",
              border: "none",
              borderRadius: 9,
              background: loading ? "#315b49" : "#10B981",
              color: "#07150f",
              fontWeight: 700,
              cursor: loading ? "wait" : "pointer",
            }}
          >
            {loading ? <Loader2 size={17} /> : <Radar size={17} />}
            {loading ? "Analyzing..." : "Predict Fire Risk"}
          </button>
        </div>
      </form>

      {result && (
        <section className="panel" style={{ padding: 25 }}>
          <div className="eyebrow"><CheckCircle2 size={14} /> MODEL RESPONSE RECEIVED</div>
          <div style={{
            display: "flex",
            justifyContent: "space-between",
            alignItems: "center",
            flexWrap: "wrap",
            gap: 20,
            marginTop: 18,
          }}>
            <div>
              <div style={{ color: "#9aada3", fontSize: 13 }}>Experimental model score</div>
              <div style={{
                fontSize: "clamp(38px, 7vw, 58px)",
                fontWeight: 750,
                color: categoryColor,
                lineHeight: 1.2,
                marginTop: 5,
              }}>
                {result.experimental_score.toFixed(2)}
                <span style={{ fontSize: 20, marginLeft: 4 }}> / 100</span>
              </div>
              <div style={{ color: "#91a69b", fontSize: 12, marginTop: 7 }}>
                Uncalibrated model score · Not a probability
              </div>
            </div>
            <div style={{
              padding: "13px 22px",
              borderRadius: 12,
              border: `1px solid ${categoryColor}`,
              color: categoryColor,
              background: `${categoryColor}12`,
              fontWeight: 750,
              letterSpacing: 1,
              fontSize: 18,
            }}>
              {result.risk_category}
            </div>
          </div>

          <div style={{
            height: 8,
            background: "#26372f",
            borderRadius: 20,
            overflow: "hidden",
            marginTop: 23,
          }}>
            <div style={{
              width: `${Math.max(0, Math.min(100, result.experimental_score))}%`,
              height: "100%",
              background: categoryColor,
              borderRadius: 20,
            }} />
          </div>

          <div style={{
            display: "flex",
            gap: 10,
            marginTop: 20,
            padding: 14,
            background: "rgba(251,191,36,0.08)",
            borderRadius: 9,
            color: "#fcd58a",
            fontSize: 12,
            lineHeight: 1.6,
          }}>
            <AlertTriangle size={18} style={{ flexShrink: 0 }} />
            {result.disclaimer} Risk category thresholds are provisional and
            have not been operationally validated.
          </div>
        </section>
      )}

      <div className="overview-data-note">
        <ShieldAlert size={17} />
        <p>
          <strong>Research limitation:</strong> This endpoint accepts manually
          entered weather values. It does not yet fetch live weather for a
          selected grid cell. Predictions are experimental and do not confirm
          an actual forest fire.
        </p>
      </div>
    </div>
  );
}


