from pathlib import Path

import pandas as pd


EXPECTED_COLUMNS = {
    "timestamp",
    "device",
    "bandwidth_utilization_pct",
    "packet_loss_pct",
    "latency_ms",
    "interface_errors",
    "cpu_usage_pct",
    "memory_usage_pct",
    "incident_label",
}


def main() -> int:
    data_path = Path("data") / "synthetic_telemetry.csv"
    frame = pd.read_csv(data_path)
    missing = EXPECTED_COLUMNS.difference(frame.columns)

    if missing:
        print(f"Missing columns: {sorted(missing)}")
        return 1

    print(f"Loaded {len(frame)} synthetic telemetry rows from {data_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
