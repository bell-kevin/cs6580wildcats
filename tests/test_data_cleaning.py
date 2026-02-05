import pandas as pd

from src.data_cleaning import build_features


def test_build_features_adds_expected_columns():
    df = pd.DataFrame(
        {
            "date": pd.date_range("2024-01-01", periods=10, freq="D"),
            "lake_elevation_ft": [4192.0 + i * 0.01 for i in range(10)],
            "temperature_c": [0.1 * i for i in range(10)],
            "precipitation_mm": [0] * 10,
            "wind_speed_kmh": [10, 12, 11, 15, 22, 25, 21, 30, 16, 18],
            "humidity_pct": [50] * 10,
        }
    )

    out = build_features(df)

    assert {"lake_level_change_7d", "day_of_year", "month", "is_high_wind_day"}.issubset(out.columns)
    assert out["lake_level_change_7d"].notna().all()
    assert out["is_high_wind_day"].isin([0, 1]).all()
