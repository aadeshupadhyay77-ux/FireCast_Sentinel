import { API_URL } from "../config";
import { useEffect, useState } from "react";
import {
  Activity,
  BrainCircuit,
  CalendarDays,
  CheckCircle2,
  Database,
  FlaskConical,
  Gauge,
  ShieldAlert,
  Target,
  Timer,
  Server,
} from "lucide-react";

const pipeline = [
  {
    number: "01",
    title: "Data preparation",
    description: "VIIRS satellite observations, Uttarakhand boundaries and 10 km spatial grid.",
    status: "Completed",
    icon: Database,
  },
  {
    number: "02",
    title: "Feature engineering",
    description: "ERA5-Land weather variables aligned with next-day satellite detection targets.",
    status: "Completed",
    icon: Activity,
  },
  {
    number: "03",
    title: "Model training",
    description: "Logistic Regression and Random Forest baselines trained on 2023 data.",
    status: "Completed",
    icon: BrainCircuit,
  },
  {
    number: "04",
    title: "Evaluation",
    description: "Chronological validation on 2024 and final testing on untouched 2025 data.",
    status: "Completed",
    icon: Gauge,
  },
];

const modelResults = [
  {
    name: "Logistic Regression",
    prAuc: "0.0830",
    rocAuc: "0.7991",
    precision: "9.06%",
    recall: "41.49%",
    f1: "0.1487",
    brier: "0.1870",
    highlight: true,
  },
  {
    name: "Random Forest",
    prAuc: "0.0700",
    rocAuc: "0.7871",
    precision: "7.00%",
    recall: "35.88%",
    f1: "0.1171",
    brier: "0.0244",
    highlight: false,
  },
];

export default function ModelInsights() {
  const [apiStatus, setApiStatus] = useState("Checking");
  const [modelAvailable, setModelAvailable] = useState(false);

  useEffect(() => {
    let active = true;

    const checkAPI = async () => {
      try {
        const response = await fetch(`${API_URL}/api/health`);
        if (!response.ok) throw new Error("API unavailable");

        const data = await response.json();

        if (active) {
          setApiStatus("Online");
          setModelAvailable(Boolean(data.model_available));
        }
      } catch {
        if (active) {
          setApiStatus("Offline");
          setModelAvailable(false);
        }
      }
    };

    checkAPI();
    const interval = window.setInterval(checkAPI, 15000);

    return () => {
      active = false;
      window.clearInterval(interval);
    };
  }, []);

  return (
    <div className="model-page">
      <section className="welcome model-hero">
        <div className="model-hero-content">
          <div className="eyebrow">MACHINE LEARNING INTELLIGENCE</div>
          <h1>From data to <span>decisions.</span></h1>
          <p>
            Explore the machine learning architecture, experimental
            performance and prediction infrastructure powering FireCast Sentinel.
          </p>
          <div className="model-hero-tags">
            <span><BrainCircuit size={14} /> ML Baselines Trained</span>
            <span><CalendarDays size={14} /> Next-day target</span>
            <span><ShieldAlert size={14} /> Research prototype</span>
          </div>
        </div>
        <div className="hero-symbol model-hero-symbol">
          <BrainCircuit size={55} />
        </div>
      </section>

      <div className="section-heading model-section-heading">
        <div>
          <div className="eyebrow">SYSTEM STATUS</div>
          <h2>Model Development</h2>
          <p>Training, evaluation and prediction service status</p>
        </div>
        <span className="prototype-tag">EXPERIMENTAL ML</span>
      </div>

      <section className="model-status-grid">
        <div className="panel model-status-card model-card-data">
          <div className="model-card-icon"><Database size={21} /></div>
          <span>Training records</span>
          <strong>273,230</strong>
          <small>Multi-year grid-day observations</small>
        </div>

        <div className="panel model-status-card model-card-target">
          <div className="model-card-icon"><Target size={21} /></div>
          <span>Positive target labels</span>
          <strong>10,139</strong>
          <small>3.71% positive class</small>
        </div>

        <div className="panel model-status-card model-card-experiment">
          <div className="model-card-icon"><FlaskConical size={21} /></div>
          <span>Baseline models</span>
          <strong>02 Trained</strong>
          <small>Logistic Regression and Random Forest</small>
        </div>

        <div className="panel model-status-card model-card-engine">
          <div className="model-card-icon"><Server size={21} /></div>
          <span>Prediction API</span>
          <strong>{apiStatus}</strong>
          <small>{modelAvailable ? "Model file available" : apiStatus === "Checking" ? "Checking backend..." : "Backend/model unavailable"}</small>
        </div>
      </section>

      <section className="panel model-dataset-panel">
        <div className="model-panel-heading">
          <div>
            <div className="eyebrow">MULTI-YEAR DATA FOUNDATION</div>
            <h3>Training Dataset Snapshot</h3>
            <p>February 2023 – June 2025 · Chronologically aligned weather and target data</p>
          </div>
          <span className="model-prototype-label">AUDITED</span>
        </div>

        <div className="model-dataset-stats">
          <div><span>Grid cells</span><strong>614</strong></div>
          <div><span>Weather dates</span><strong>445</strong></div>
          <div><span>Features</span><strong>09</strong></div>
          <div><span>Missing values</span><strong className="model-good-value">0</strong></div>
        </div>

        <div className="model-validation-strip">
          <CheckCircle2 size={17} />
          <span>
            Multi-year dataset audit passed: unique grid-date records,
            next-day target alignment, binary labels and no missing feature values.
          </span>
        </div>
      </section>

      <section className="panel model-pipeline">
        <div className="panel-heading">
          <div>
            <div className="eyebrow">EXPERIMENTATION WORKFLOW</div>
            <h3>ML Pipeline</h3>
            <p>Chronological model development and evaluation</p>
          </div>
          <span className="model-pipeline-count">04 STAGES</span>
        </div>

        <div className="pipeline-list">
          {pipeline.map((step) => {
            const Icon = step.icon;
            return (
              <div className="pipeline-step" key={step.number}>
                <div className="pipeline-number">{step.number}</div>
                <div className="model-pipeline-icon"><Icon size={19} /></div>
                <div className="pipeline-info">
                  <strong>{step.title}</strong>
                  <p>{step.description}</p>
                </div>
                <span className={`pipeline-status ${step.status.toLowerCase()}`}>
                  {step.status}
                </span>
              </div>
            );
          })}
        </div>
      </section>

      <section className="panel model-evaluation-panel" style={{ marginBottom: 22 }}>
        <div className="eyebrow">UNSEEN 2025 TEST SET</div>
        <h3>Model Performance Comparison</h3>
        <p>
          Both models were evaluated using thresholds selected on 2024 validation data.
          The 2025 test set was not used for model selection.
        </p>

        {modelResults.map((model) => (
          <div className="model-metric-list" key={model.name} style={{ marginTop: 18 }}>
            <div className="model-metric-item">
              <div>
                <strong>{model.name}</strong>
                <span>{model.highlight ? "Stronger classification baseline on this test set" : "Alternative ensemble baseline"}</span>
              </div>
              <span className="model-metric-pending">{model.highlight ? "Best F1" : "Compared"}</span>
            </div>
            <div className="model-dataset-stats">
              <div><span>PR-AUC</span><strong>{model.prAuc}</strong></div>
              <div><span>ROC-AUC</span><strong>{model.rocAuc}</strong></div>
              <div><span>Precision</span><strong>{model.precision}</strong></div>
              <div><span>Recall</span><strong>{model.recall}</strong></div>
              <div><span>F1 Score</span><strong>{model.f1}</strong></div>
              <div><span>Brier Score</span><strong>{model.brier}</strong></div>
            </div>
          </div>
        ))}
      </section>

      <section className="model-lower-grid">
        <div className="panel model-methodology">
          <div className="eyebrow">PROBLEM DEFINITION</div>
          <h3><Target size={18} /> Prediction Target</h3>
          <p>
            Estimate whether a qualifying VIIRS satellite detection will be
            recorded in a 10 km grid cell on the next UTC calendar day,
            using environmental information from the reference day.
          </p>

          <h3><Timer size={18} /> Validation Strategy</h3>
          <p>
            2023 was used for training, 2024 for validation and 2025
            for final testing. This chronological split helps assess
            performance on later observations.
          </p>

          <h3><ShieldAlert size={18} /> Important Limitation</h3>
          <p>
            No satellite detection does not prove that no fire occurred.
            VIIRS detections may include agricultural or other thermal
            activity and are not confirmed forest-fire incidents.
          </p>
        </div>

        <div className="panel model-evaluation-panel">
          <div className="eyebrow">INTERPRETATION</div>
          <h3>What the metrics tell us</h3>
          <p>Performance is affected by the low frequency of positive detections.</p>

          <div className="model-metric-list">
            <div className="model-metric-item">
              <div><strong>PR-AUC</strong><span>Useful for imbalanced targets</span></div>
              <span className="model-metric-pending">Measured</span>
            </div>
            <div className="model-metric-item">
              <div><strong>Recall</strong><span>Share of positive cases detected</span></div>
              <span className="model-metric-pending">Measured</span>
            </div>
            <div className="model-metric-item">
              <div><strong>Precision</strong><span>Share of predicted positives that were positive</span></div>
              <span className="model-metric-pending">Measured</span>
            </div>
            <div className="model-metric-item">
              <div><strong>Brier Score</strong><span>Mean squared probability error</span></div>
              <span className="model-metric-pending">Measured</span>
            </div>
          </div>
        </div>
      </section>

      <div className="model-final-note">
        <ShieldAlert size={19} />
        <p>
          <strong>Research status:</strong> These are experimental baseline results,
          not operationally validated fire forecasts. Model scores are uncalibrated
          and must not be interpreted as real-world fire probabilities. Further
          calibration, independent validation and field verification are required.
        </p>
      </div>
    </div>
  );
}
