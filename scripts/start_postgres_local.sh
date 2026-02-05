#!/usr/bin/env bash
set -euo pipefail

PGDATA_DIR="${PGDATA_DIR:-$PWD/.postgres-data}"
PGPORT="${PGPORT:-5432}"

if ! command -v initdb >/dev/null 2>&1; then
  echo "PostgreSQL binaries not found. Install postgresql package first." >&2
  exit 1
fi

if [ ! -d "$PGDATA_DIR" ]; then
  initdb -D "$PGDATA_DIR"
fi

pg_ctl -D "$PGDATA_DIR" -l "$PGDATA_DIR/server.log" -o "-p $PGPORT" start
sleep 2
createdb -p "$PGPORT" northern_utah || true
psql -p "$PGPORT" -d postgres -c "ALTER USER postgres WITH PASSWORD 'postgres';" || true

echo "PostgreSQL started on port $PGPORT with DB northern_utah"
