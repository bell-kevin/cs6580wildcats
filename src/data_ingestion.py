"""Download raw datasets for the Northern Utah capstone project."""

from __future__ import annotations

import json
from pathlib import Path

import requests

from src.config import (
    END_DATE,
    OGDEN_LATITUDE,
    OGDEN_LONGITUDE,
    OPEN_METEO_RAW_FILE,
    RAW_DIR,
    START_DATE,
    USGS_RAW_FILE,
    USGS_SITE,
)


def ensure_directories() -> None:
    """Ensure expected data directories exist before file writes."""
    RAW_DIR.mkdir(parents=True, exist_ok=True)


def build_usgs_url() -> str:
    """Build a daily-values endpoint URL for Great Salt Lake elevation."""
    return (
        "https://waterservices.usgs.gov/nwis/dv/"
        f"?format=rdb&sites={USGS_SITE}&startDT={START_DATE}&endDT={END_DATE}"
        "&parameterCd=62614&siteStatus=all"
    )


def build_open_meteo_url() -> str:
    """Build the Open-Meteo archive URL for Ogden daily weather data."""
    return (
        "https://archive-api.open-meteo.com/v1/archive"
        f"?latitude={OGDEN_LATITUDE}&longitude={OGDEN_LONGITUDE}"
        f"&start_date={START_DATE}&end_date={END_DATE}"
        "&daily=temperature_2m_mean,precipitation_sum,"
        "wind_speed_10m_max,relative_humidity_2m_mean"
        "&timezone=America%2FDenver"
    )


def download_file(url: str, destination: Path) -> None:
    """Download and persist raw response content from a URL."""
    response = requests.get(url, timeout=60)
    response.raise_for_status()
    destination.write_bytes(response.content)


def ingest_all() -> None:
    """Download and store all required upstream datasets."""
    ensure_directories()
    download_file(build_usgs_url(), USGS_RAW_FILE)

    weather_response = requests.get(build_open_meteo_url(), timeout=60)
    weather_response.raise_for_status()
    OPEN_METEO_RAW_FILE.write_text(json.dumps(weather_response.json(), indent=2))


if __name__ == "__main__":
    ingest_all()
    print(f"Saved USGS data to: {USGS_RAW_FILE}")
    print(f"Saved Open-Meteo data to: {OPEN_METEO_RAW_FILE}")
