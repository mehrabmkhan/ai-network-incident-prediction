from pathlib import Path

import pandas as pd


EXPECTED_COLUMNS = [
    "timestamp",
    "device",
    "bandwidth_utilization_pct",
    "packet_loss_pct",
    "latency_ms",
    "interface_errors",
    "cpu_usage_pct",
    "memory_usage_pct",
    "incident_label",
]


def load_telemetry(path: str | Path) -> pd.DataFrame:
    frame = pd.read_csv(path)
    missing = [column for column in EXPECTED_COLUMNS if column not in frame.columns]
    if missing:
        raise ValueError(f"Telemetry file is missing columns: {', '.join(missing)}")
    return frame[EXPECTED_COLUMNS].copy()
