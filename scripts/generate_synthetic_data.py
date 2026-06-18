from pathlib import Path
from random import Random

import pandas as pd


def incident_label(row: dict) -> str:
    score = 0
    if row["packet_loss_pct"] > 1.5:
        score += 2
    if row["latency_ms"] > 180:
        score += 2
    if row["bandwidth_utilization_pct"] > 85:
        score += 1
    if row["interface_errors"] > 18:
        score += 2
    if row["cpu_usage_pct"] > 88:
        score += 1
    if row["memory_usage_pct"] > 86:
        score += 1

    if score >= 4:
        return "high"
    if score >= 2:
        return "medium"
    return "low"


def build_rows(seed: int = 7, count: int = 240) -> pd.DataFrame:
    rng = Random(seed)
    devices = ["leaf-01", "leaf-02", "spine-01", "border-01", "firewall-01"]
    rows: list[dict] = []

    for index in range(count):
        row = {
            "timestamp": f"2026-06-01T{index % 24:02d}:{(index * 5) % 60:02d}:00Z",
            "device": rng.choice(devices),
            "bandwidth_utilization_pct": round(min(100, max(5, rng.gauss(58, 18))), 1),
            "packet_loss_pct": round(max(0, rng.gauss(0.6, 0.7)), 2),
            "latency_ms": round(max(5, rng.gauss(95, 42)), 1),
            "interface_errors": max(0, int(rng.gauss(6, 7))),
            "cpu_usage_pct": round(min(100, max(5, rng.gauss(62, 17))), 1),
            "memory_usage_pct": round(min(100, max(5, rng.gauss(61, 15))), 1),
        }

        if rng.random() < 0.1:
            row["packet_loss_pct"] = round(row["packet_loss_pct"] + rng.uniform(1.2, 3.5), 2)
        if rng.random() < 0.12:
            row["latency_ms"] = round(row["latency_ms"] + rng.uniform(70, 180), 1)
        if rng.random() < 0.08:
            row["interface_errors"] += rng.randint(10, 30)
        if rng.random() < 0.1:
            row["bandwidth_utilization_pct"] = round(min(100, row["bandwidth_utilization_pct"] + rng.uniform(15, 35)), 1)

        row["incident_label"] = incident_label(row)
        rows.append(row)

    return pd.DataFrame(rows)


def main() -> int:
    data_dir = Path("data")
    data_dir.mkdir(parents=True, exist_ok=True)
    frame = build_rows()
    frame.to_csv(data_dir / "synthetic_telemetry.csv", index=False)
    print(f"Wrote {len(frame)} rows to {data_dir / 'synthetic_telemetry.csv'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
