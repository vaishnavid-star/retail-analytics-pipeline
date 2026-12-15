# Retail Analytics Pipeline
[![Data Pipeline CI](https://github.com/vaishnavid-star/retail-analytics-pipeline/actions/workflows/pipeline.yml/badge.svg)](https://github.com/vaishnavid-star/retail-analytics-pipeline/actions/workflows/pipeline.yml)

A local data engineering portfolio example using Python, DuckDB and dbt with synthetic order change events. It demonstrates idempotent event ingestion, latest-version deduplication, logical deletes, fact modeling and sales reconciliation.

## Run locally

```sh
python -m pip install -r requirements.txt
python ingest.py
dbt build --profiles-dir .
```

Expected output: two active orders totaling 60.00. Re-running ingestion does not duplicate events. Gold tables are rebuilt by dbt; only raw ingestion is incremental. This is a simulated CDC example, not a live replication connector or production deployment.

## Architecture

Bronze (raw events) → Silver (latest active orders) → Gold (order facts and customer sales aggregates).

Tests cover uniqueness, non-null keys and amount reconciliation. No employer data or code is included.
