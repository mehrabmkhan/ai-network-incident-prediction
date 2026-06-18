from pathlib import Path

from ai_network_incident_prediction.data import EXPECTED_COLUMNS, load_telemetry


def test_load_telemetry_has_expected_columns(tmp_path: Path):
    data_path = tmp_path / "telemetry.csv"
    data_path.write_text(
        ",".join(EXPECTED_COLUMNS) + "\n" + ",".join(["1"] * len(EXPECTED_COLUMNS)),
        encoding="utf-8",
    )

    frame = load_telemetry(data_path)
    assert list(frame.columns) == EXPECTED_COLUMNS
