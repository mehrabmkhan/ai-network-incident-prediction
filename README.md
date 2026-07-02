# AI network incident prediction

This repo contains a small AIOps-style workflow for network incident risk scoring.

It uses synthetic telemetry only. The sample data is generated locally and kept in the repo so the project stays runnable without external dependencies or private logs.

## What this demonstrates

- a synthetic telemetry generator
- a lightweight incident-risk classifier
- a NOC-style Markdown report
- sample data and example outputs
- tests for the data and report paths
- CI checks for package install, syntax, sample data validation, and unit tests

## Data fields

The sample telemetry includes:

- bandwidth utilization
- packet loss
- latency
- interface errors
- CPU usage
- memory usage
- historical incident labels

## Layout

- `data/` synthetic sample telemetry only
- `src/` package code and CLI entry points
- `tests/` pytest coverage for the core paths
- `reports/` example outputs from a local run
- `docs/` project notes and validation steps
- `diagrams/` architecture sketch
- `screenshots/` placeholder only

## Local setup

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -e . -r requirements.txt
```

## Train the model

```bash
python -m ai_network_incident_prediction.cli train --data data/synthetic_telemetry.csv --model artifacts/incident_model.joblib
```

## Generate the report

```bash
python -m ai_network_incident_prediction.cli report --data data/synthetic_telemetry.csv --model artifacts/incident_model.joblib --output reports/noc_summary.md
```

## Validation

```bash
pytest
python scripts/validate_sample_data.py
```

CI runs package install, syntax compilation, sample data validation, and pytest on relevant pushes and pull requests.

## Cleanup

Remove `artifacts/` and any files under `reports/` that you created locally.
