from dataclasses import dataclass
from pathlib import Path

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

from .data import EXPECTED_COLUMNS


FEATURE_COLUMNS = [
    "bandwidth_utilization_pct",
    "packet_loss_pct",
    "latency_ms",
    "interface_errors",
    "cpu_usage_pct",
    "memory_usage_pct",
]


@dataclass
class TrainingResult:
    model: RandomForestClassifier
    label_encoder: LabelEncoder
    accuracy: float
    report_text: str
    confusion: list[list[int]]


def train_incident_model(frame: pd.DataFrame, random_state: int = 42) -> TrainingResult:
    missing = [column for column in EXPECTED_COLUMNS if column not in frame.columns]
    if missing:
        raise ValueError(f"Missing telemetry columns: {', '.join(missing)}")

    features = frame[FEATURE_COLUMNS]
    labels = frame["incident_label"]

    encoder = LabelEncoder()
    encoded_labels = encoder.fit_transform(labels)

    x_train, x_test, y_train, y_test = train_test_split(
        features,
        encoded_labels,
        test_size=0.25,
        random_state=random_state,
        stratify=encoded_labels,
    )

    model = RandomForestClassifier(n_estimators=200, random_state=random_state, class_weight="balanced")
    model.fit(x_train, y_train)

    predictions = model.predict(x_test)
    accuracy = accuracy_score(y_test, predictions)
    report_text = classification_report(y_test, predictions, target_names=encoder.classes_, zero_division=0)
    confusion = confusion_matrix(y_test, predictions).tolist()

    return TrainingResult(model=model, label_encoder=encoder, accuracy=accuracy, report_text=report_text, confusion=confusion)


def save_model(path: str | Path, result: TrainingResult) -> None:
    payload = {
        "model": result.model,
        "label_encoder": result.label_encoder,
        "feature_columns": FEATURE_COLUMNS,
        "accuracy": result.accuracy,
        "report_text": result.report_text,
        "confusion": result.confusion,
    }
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(payload, path)


def load_model(path: str | Path) -> dict:
    return joblib.load(path)
