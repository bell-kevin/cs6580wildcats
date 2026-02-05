"""Train and evaluate predictive models for Northern Utah wind-risk patterns."""

from __future__ import annotations

import json

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split

from src.config import (
    CORRELATION_FIG,
    FEATURE_IMPORTANCE_FIG,
    JOINED_DATA_FILE,
    MODEL_METRICS_FILE,
    RESULTS_DIR,
    TARGET_DIST_FIG,
)


def load_dataset() -> pd.DataFrame:
    """Load cleaned dataset for modeling and EDA outputs."""
    return pd.read_csv(JOINED_DATA_FILE, parse_dates=["date"])


def make_figures(df: pd.DataFrame) -> None:
    """Generate required visual artifacts for sprint deliverables."""
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    plt.figure(figsize=(8, 5))
    sns.histplot(df["wind_speed_kmh"], bins=30, kde=True)
    plt.title("Distribution of Daily Max Wind Speed (Ogden)")
    plt.xlabel("Wind Speed (km/h)")
    plt.tight_layout()
    plt.savefig(TARGET_DIST_FIG)
    plt.close()

    corr_cols = [
        "lake_elevation_ft",
        "lake_level_change_7d",
        "temperature_c",
        "precipitation_mm",
        "humidity_pct",
        "wind_speed_kmh",
    ]
    plt.figure(figsize=(8, 6))
    sns.heatmap(df[corr_cols].corr(numeric_only=True), annot=True, cmap="coolwarm", fmt=".2f")
    plt.title("Feature Correlation Heatmap")
    plt.tight_layout()
    plt.savefig(CORRELATION_FIG)
    plt.close()


def train_model(df: pd.DataFrame) -> dict:
    """Train a random forest regressor and return performance metrics."""
    feature_cols = [
        "lake_elevation_ft",
        "lake_level_change_7d",
        "temperature_c",
        "precipitation_mm",
        "humidity_pct",
        "day_of_year",
        "month",
    ]
    X = df[feature_cols]
    y = df["wind_speed_kmh"]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = RandomForestRegressor(n_estimators=300, random_state=42)
    model.fit(X_train, y_train)
    preds = model.predict(X_test)

    metrics = {
        "r2": float(r2_score(y_test, preds)),
        "mae": float(mean_absolute_error(y_test, preds)),
        "rows": int(len(df)),
    }

    importances = pd.Series(model.feature_importances_, index=feature_cols).sort_values(ascending=False)
    plt.figure(figsize=(8, 5))
    sns.barplot(x=importances.values, y=importances.index)
    plt.title("Random Forest Feature Importance")
    plt.xlabel("Importance")
    plt.tight_layout()
    plt.savefig(FEATURE_IMPORTANCE_FIG)
    plt.close()

    return metrics


def run_modeling_pipeline() -> dict:
    """Execute end-to-end modeling and persist metrics/figures."""
    df = load_dataset()
    make_figures(df)
    metrics = train_model(df)
    MODEL_METRICS_FILE.write_text(json.dumps(metrics, indent=2))
    return metrics


if __name__ == "__main__":
    output = run_modeling_pipeline()
    print(json.dumps(output, indent=2))
