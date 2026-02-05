"""Clean and join Northern Utah raw datasets into model-ready data."""

from __future__ import annotations

import json

import pandas as pd

from src.config import JOINED_DATA_FILE, OPEN_METEO_RAW_FILE, PROCESSED_DIR, USGS_RAW_FILE


def load_usgs_levels() -> pd.DataFrame:
    """Read USGS RDB format into a tidy daily lake-level dataframe."""
    df = pd.read_csv(USGS_RAW_FILE, comment="#", sep="\t", dtype=str)
    df = df[df["agency_cd"] != "5s"].copy()
    value_col = [col for col in df.columns if "_62614_" in col][0]
    result = df[["datetime", value_col]].rename(columns={"datetime": "date", value_col: "lake_elevation_ft"})
    result["date"] = pd.to_datetime(result["date"])
    result["lake_elevation_ft"] = pd.to_numeric(result["lake_elevation_ft"], errors="coerce")
    return result.dropna(subset=["lake_elevation_ft"])


def load_open_meteo_weather() -> pd.DataFrame:
    """Read weather JSON and convert daily arrays into a dataframe."""
    payload = json.loads(OPEN_METEO_RAW_FILE.read_text())
    daily = payload["daily"]
    df = pd.DataFrame(
        {
            "date": pd.to_datetime(daily["time"]),
            "temperature_c": daily["temperature_2m_mean"],
            "precipitation_mm": daily["precipitation_sum"],
            "wind_speed_kmh": daily["wind_speed_10m_max"],
            "humidity_pct": daily["relative_humidity_2m_mean"],
        }
    )
    return df


def build_features(df: pd.DataFrame) -> pd.DataFrame:
    """Add engineered features used in exploratory analysis and modeling."""
    out = df.sort_values("date").copy()
    out["lake_level_change_7d"] = out["lake_elevation_ft"] - out["lake_elevation_ft"].shift(7)
    out["day_of_year"] = out["date"].dt.dayofyear
    out["month"] = out["date"].dt.month
    out["is_high_wind_day"] = (out["wind_speed_kmh"] >= out["wind_speed_kmh"].quantile(0.8)).astype(int)
    return out.dropna().reset_index(drop=True)


def clean_and_join() -> pd.DataFrame:
    """Create the final joined dataset from both upstream sources."""
    levels = load_usgs_levels()
    weather = load_open_meteo_weather()
    joined = levels.merge(weather, on="date", how="inner")
    features = build_features(joined)

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    features.to_csv(JOINED_DATA_FILE, index=False)
    return features


if __name__ == "__main__":
    final_df = clean_and_join()
    print(f"Final dataset rows: {len(final_df)}")
    print(f"Saved processed data to: {JOINED_DATA_FILE}")
