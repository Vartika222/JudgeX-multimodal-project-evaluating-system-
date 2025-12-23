from pathlib import Path
import numpy as np
import pandas as pd
import joblib
import pmdarima as pm
import matplotlib
matplotlib.use("Agg") 
import matplotlib.pyplot as plt
import io
import base64

from src.impact_scorer.mini_curve_generator import generate_mini_curve_from_github

# ============================================================
#  Load Models & Paths
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[2]
MODELS_DIR = BASE_DIR / "models" / "impact"
ARTIFACTS_DIR = BASE_DIR / "data" / "artifacts"

STATIC_MODEL_PATH = MODELS_DIR / "static_impact_model.pkl"
STATIC_FEAT_COLS_PATH = MODELS_DIR / "static_impact_feature_cols.pkl"
KMEANS_PATH = MODELS_DIR / "archetype_clustering" / "kmeans.pkl"
PROTOTYPES_PATH = ARTIFACTS_DIR / "archetype_prototypes.npy"
ARIMA_DIR = MODELS_DIR / "arima"

static_model = joblib.load(STATIC_MODEL_PATH)
static_feature_cols = joblib.load(STATIC_FEAT_COLS_PATH)
kmeans = joblib.load(KMEANS_PATH)
prototypes = np.load(PROTOTYPES_PATH)

HORIZON = prototypes.shape[1]

# ============================================================
#  Plot → Base64 Helper
# ============================================================

def curve_to_base64(curve, title="Curve"):
    plt.figure(figsize=(5, 3))
    plt.plot(curve, linewidth=2)
    plt.title(title)
    plt.tight_layout()

    buf = io.BytesIO()
    plt.savefig(buf, format="png")
    plt.close()
    buf.seek(0)

    return base64.b64encode(buf.read()).decode("utf-8")

# ============================================================
#  Feature Extraction
# ============================================================

def extract_curve_features(curve):
    curve = np.array(curve).astype(float)
    T = len(curve)

    return {
        "mean": curve.mean(),
        "std": curve.std(),
        "max": curve.max(),
        "peak_pos": (np.argmax(curve) / (T - 1)) if T > 1 else 0,
        "early_slope": (
            (curve[: max(2, T // 3)][-1] - curve[0]) / len(curve[: max(2, T // 3)])
            if len(curve) > 1 else 0
        ),
        "decay_slope": (
            (curve[-1] - curve[int((np.argmax(curve)/(T-1))*(T-1))]) / T if T > 1 else 0
        ),
        "auc": curve.sum() / T if T > 0 else 0,
    }

# ============================================================
#  General Curve Utilities
# ============================================================

def resample_curve_to_horizon(curve, horizon=HORIZON):
    curve = np.array(curve).astype(float)
    T = len(curve)
    return np.interp(np.linspace(0, 1, horizon), np.linspace(0, 1, T), curve)

def smooth_curve(curve, window=3):
    if window <= 1:
        return curve
    kernel = np.ones(window) / window
    return np.convolve(curve, kernel, mode="same")

# ============================================================
#  Clustering + Forecast Models
# ============================================================

def classify_mini_curve(curve_mini):
    cr = resample_curve_to_horizon(curve_mini)
    return int(kmeans.predict(cr.reshape(1, -1))[0])

def compute_cluster_confidence(curve_mini):
    cr = resample_curve_to_horizon(curve_mini).reshape(1, -1)
    dists = kmeans.transform(cr)[0]

    d_sorted = np.sort(dists)
    primary = d_sorted[0]
    second = d_sorted[1] if len(d_sorted) > 1 else primary

    if second == 0:
        raw = 1.0
    else:
        raw = 1.0 - (primary / (second + 1e-8))

    return float(max(0.0, min(raw, 1.0)))

def simulate_archetype_forecast(cluster_id, horizon=30, scale=1.0):
    base = prototypes[cluster_id]
    return np.interp(
        np.linspace(0, 1, horizon),
        np.linspace(0, 1, len(base)),
        base
    ) * scale

# ============================================================
#  ARIMA Forecasting
# ============================================================

def load_arima_model(cluster_id):
    path = ARIMA_DIR / f"arima_cluster_{cluster_id}.pkl"
    return joblib.load(path)

def arima_forecast_from_curve(curve_mini, horizon=30):
    try:
        model = pm.auto_arima(
            curve_mini,
            seasonal=False,
            suppress_warnings=True,
            error_action="ignore"
        )
        return np.array(model.predict(n_periods=horizon))
    except:
        return np.zeros(horizon)

def combine_forecasts(archetype_fc, arima_fc, w1=0.6, w2=0.4):
    return (w1 * archetype_fc) + (w2 * arima_fc)

# ============================================================
#  Hybrid Behavioral Analysis
# ============================================================

def compute_behavioral_impact_score(forecast_curve):
    fc = np.array(forecast_curve).astype(float)
    fc_norm = fc / fc.max() if fc.max() > 0 else fc
    T = len(fc_norm)

    auc = fc_norm.sum() / T
    max_peak = fc_norm.max()
    early_slope = (fc_norm[T // 4] - fc_norm[0]) / (T // 4)

    score = 0.4 * auc + 0.35 * max_peak + 0.25 * max(early_slope, 0)
    return float(max(0.0, min(score, 1.0)))

def analyze_mini_curve_behavior(curve_mini, horizon=30, scale=1.0):
    cid = classify_mini_curve(curve_mini)

    archetype_raw = simulate_archetype_forecast(cid, horizon, scale)
    arima_raw = arima_forecast_from_curve(curve_mini, horizon)
    hybrid_raw = combine_forecasts(archetype_raw, arima_raw)

    hybrid_smoothed = smooth_curve(hybrid_raw)

    return {
        "cluster_id": cid,
        "archetype_raw": archetype_raw,
        "arima_raw": arima_raw,
        "hybrid_raw": hybrid_raw,
        "hybrid_smoothed": hybrid_smoothed,
        "cluster_confidence": compute_cluster_confidence(curve_mini),
        "behavioral_score": compute_behavioral_impact_score(hybrid_smoothed),
    }

# ============================================================
#  Static ML Impact
# ============================================================

def predict_static_impact_from_curve(curve_mini):
    df = pd.DataFrame([extract_curve_features(curve_mini)])[static_feature_cols]
    return float(static_model.predict(df)[0])

# ============================================================
#  Final Impact Score
# ============================================================

def compute_final_impact_score_from_curve(curve_mini, horizon=30, scale=1.0):
    static_score = predict_static_impact_from_curve(curve_mini)
    beh = analyze_mini_curve_behavior(curve_mini, horizon, scale)

    final_score = 0.55 * static_score + 0.45 * beh["behavioral_score"]

    return {
        **beh,
        "static_impact": static_score,
        "final_impact_score": float(final_score),
    }

# ============================================================
#  JSON Helper
# ============================================================

def to_py(obj):
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    if isinstance(obj, (np.float32, np.float64)):
        return float(obj)
    if isinstance(obj, (np.int32, np.int64)):
        return int(obj)
    if isinstance(obj, dict):
        return {k: to_py(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [to_py(v) for v in obj]
    return obj

# ============================================================
#  Public API Function
# ============================================================

def score_github_project(github_url: str):
    mini = generate_mini_curve_from_github(github_url)
    mini_curve = mini["mini_curve"]
    category = mini["category"]

    impact = compute_final_impact_score_from_curve(mini_curve)
    impact_clean = to_py(impact)

    impact_clean["mini_curve"] = to_py(mini_curve)
    impact_clean["project_category"] = category
    impact_clean["repo_analysis"] = to_py(mini["analysis"])

    impact_clean["plots"] = {
        "mini_curve_png": curve_to_base64(mini_curve, "Mini Curve"),
        "archetype_forecast_png": curve_to_base64(impact_clean["archetype_raw"], "Archetype Forecast"),
        "arima_forecast_png": curve_to_base64(impact_clean["arima_raw"], "ARIMA Forecast"),
        "hybrid_forecast_png": curve_to_base64(impact_clean["hybrid_raw"], "Hybrid Forecast"),
        "hybrid_smoothed_png": curve_to_base64(impact_clean["hybrid_smoothed"], "Hybrid Smoothed Forecast"),
    }

    return impact_clean

