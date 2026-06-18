from scripts.generate_synthetic_data import build_rows
from ai_network_incident_prediction.model import train_incident_model


def test_training_runs_on_synthetic_data():
    frame = build_rows(count=120)
    result = train_incident_model(frame)

    assert result.accuracy > 0.7
    assert len(result.confusion) >= 2
    assert all(len(row) == len(result.confusion) for row in result.confusion)
