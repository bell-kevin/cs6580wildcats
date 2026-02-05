#!/usr/bin/env bash
set -euo pipefail

python -m src.data_ingestion
python -m src.data_cleaning
python -m src.modeling
python -m src.database
