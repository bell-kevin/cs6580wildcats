"""Load processed datasets into PostgreSQL for analytics consumption."""

from __future__ import annotations

import json
import os

import pandas as pd
from sqlalchemy import create_engine, text

from src.config import JOINED_DATA_FILE, MODEL_METRICS_FILE


def get_database_url() -> str:
    """Build database URL from env vars or defaults for local postgres."""
    return os.getenv("DATABASE_URL", "postgresql+psycopg://postgres:postgres@localhost:5432/northern_utah")


def load_to_postgres() -> None:
    """Create schema/tables and load processed data plus model metrics."""
    engine = create_engine(get_database_url())
    df = pd.read_csv(JOINED_DATA_FILE)
    metrics = json.loads(MODEL_METRICS_FILE.read_text())

    with engine.begin() as conn:
        conn.execute(text("CREATE SCHEMA IF NOT EXISTS analytics"))
        df.to_sql("environment_daily", con=conn, schema="analytics", if_exists="replace", index=False)
        conn.execute(text("DROP TABLE IF EXISTS analytics.model_metrics"))
        conn.execute(
            text(
                """
                CREATE TABLE analytics.model_metrics (
                    run_id SERIAL PRIMARY KEY,
                    r2 DOUBLE PRECISION NOT NULL,
                    mae DOUBLE PRECISION NOT NULL,
                    rows_processed INTEGER NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
                """
            )
        )
        conn.execute(
            text("INSERT INTO analytics.model_metrics (r2, mae, rows_processed) VALUES (:r2, :mae, :rows)"),
            metrics,
        )


if __name__ == "__main__":
    load_to_postgres()
    print("Loaded analytics.environment_daily and analytics.model_metrics")
