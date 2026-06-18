from pathlib import Path

import pandas as pd

from .model import FEATURE_COLUMNS


def score_telemetry(frame: pd.DataFrame, model_payload: dict) -> pd.DataFrame:
    model = model_payload["model"]
    encoder = model_payload["label_encoder"]
    features = frame[FEATURE_COLUMNS]
    probabilities = model.predict_proba(features)
    predicted = model.predict(features)

    scored = frame.copy()
    scored["predicted_risk"] = encoder.inverse_transform(predicted)
    scored["risk_probability"] = probabilities.max(axis=1)
    severity_order = {"high": 3, "medium": 2, "low": 1}
    scored["risk_severity"] = scored["predicted_risk"].map(severity_order)
    scored = scored.sort_values(["risk_severity", "risk_probability"], ascending=[False, False])
    return scored.drop(columns=["risk_severity"])


def build_noc_report(scored: pd.DataFrame, accuracy: float) -> str:
    counts = scored["predicted_risk"].value_counts().reindex(["high", "medium", "low"], fill_value=0)
    top_rows = scored.head(8)[
        [
            "timestamp",
            "device",
            "bandwidth_utilization_pct",
            "packet_loss_pct",
            "latency_ms",
            "interface_errors",
            "cpu_usage_pct",
            "memory_usage_pct",
            "predicted_risk",
            "risk_probability",
        ]
    ]

    lines = [
        "# NOC incident risk summary",
        "",
        "This report is based on synthetic telemetry only.",
        "",
        f"- Model accuracy: {accuracy:.3f}",
        f"- High risk rows: {int(counts['high'])}",
        f"- Medium risk rows: {int(counts['medium'])}",
        f"- Low risk rows: {int(counts['low'])}",
        "",
        "## Highest risk rows",
        "",
    ]

    for _, row in top_rows.iterrows():
        lines.append(
            f"- {row['timestamp']} | {row['device']} | {row['predicted_risk']} | prob={row['risk_probability']:.2f} | "
            f"bw={row['bandwidth_utilization_pct']}% loss={row['packet_loss_pct']}% latency={row['latency_ms']}ms errors={row['interface_errors']} cpu={row['cpu_usage_pct']}% mem={row['memory_usage_pct']}%"
        )

    lines.extend(
        [
            "",
            "## NOC notes",
            "",
            "- Review the high-risk links first; most of them combine packet loss, latency, and interface errors.",
            "- If a device keeps showing medium risk during business hours, check capacity headroom and error counters.",
            "- The labels are synthetic and should be treated as training data for lab work only.",
        ]
    )

    return "\n".join(lines)


def write_report(path: str | Path, report: str) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(report, encoding="utf-8")
