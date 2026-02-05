import pandas as pd

from src.modeling import train_model


def test_train_model_returns_metrics_dict():
    rows = 100
    df = pd.DataFrame(
        {
            "date": pd.date_range("2024-01-01", periods=rows, freq="D"),
            "lake_elevation_ft": [4192 + i * 0.001 for i in range(rows)],
            "lake_level_change_7d": [0 if i < 7 else 0.005 for i in range(rows)],
            "temperature_c": [i % 20 for i in range(rows)],
            "precipitation_mm": [0.1 * (i % 5) for i in range(rows)],
            "humidity_pct": [40 + (i % 30) for i in range(rows)],
            "day_of_year": [((i % 365) + 1) for i in range(rows)],
            "month": [((i % 12) + 1) for i in range(rows)],
            "wind_speed_kmh": [15 + (i % 10) for i in range(rows)],
        }
    )

    metrics = train_model(df)

    assert set(metrics.keys()) == {"r2", "mae", "rows"}
    assert metrics["rows"] == rows
    assert metrics["mae"] >= 0
