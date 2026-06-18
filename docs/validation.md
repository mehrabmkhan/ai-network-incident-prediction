# Validation

Run these commands from the repo root:

```bash
pytest
python scripts\validate_sample_data.py
python -m ai_network_incident_prediction.cli train --data data\synthetic_telemetry.csv --model artifacts\incident_model.joblib
python -m ai_network_incident_prediction.cli report --data data\synthetic_telemetry.csv --model artifacts\incident_model.joblib --output reports\noc_summary.md
```

What to check:

- the synthetic dataset loads without missing columns
- the training step writes a model artifact
- the report includes the highest-risk rows and a short summary of model performance
