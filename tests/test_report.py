from scripts.generate_synthetic_data import build_rows
from ai_network_incident_prediction.model import train_incident_model
from ai_network_incident_prediction.report import build_noc_report, score_telemetry


def test_report_mentions_synthetic_data():
    frame = build_rows(count=80)
    result = train_incident_model(frame)
    scored = score_telemetry(frame, {"model": result.model, "label_encoder": result.label_encoder})
    report = build_noc_report(scored, result.accuracy)

    assert "synthetic telemetry" in report
    assert "NOC incident risk summary" in report
