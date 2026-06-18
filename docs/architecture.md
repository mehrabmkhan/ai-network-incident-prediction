# Architecture

The workflow is split into three small steps.

1. Generate or load synthetic network telemetry.
2. Train a classifier that predicts incident risk levels from the telemetry.
3. Use the predictions to produce a short NOC-style report for review.

The synthetic labels are rule-based so the data remains explainable. That makes the model useful for lab work, feature review, and report generation without pretending to be production telemetry.
