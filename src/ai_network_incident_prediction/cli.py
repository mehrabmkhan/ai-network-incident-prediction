from argparse import ArgumentParser
from pathlib import Path

from .data import load_telemetry
from .model import load_model, save_model, train_incident_model
from .report import build_noc_report, score_telemetry, write_report


def build_parser() -> ArgumentParser:
    parser = ArgumentParser(prog="ai-network-incident-prediction")
    subparsers = parser.add_subparsers(dest="command", required=True)

    train_parser = subparsers.add_parser("train", help="Train the incident risk classifier")
    train_parser.add_argument("--data", required=True)
    train_parser.add_argument("--model", required=True)

    report_parser = subparsers.add_parser("report", help="Generate a NOC-style report")
    report_parser.add_argument("--data", required=True)
    report_parser.add_argument("--model", required=True)
    report_parser.add_argument("--output", required=True)

    return parser


def main() -> None:
    args = build_parser().parse_args()

    if args.command == "train":
        frame = load_telemetry(args.data)
        result = train_incident_model(frame)
        save_model(args.model, result)
        print(f"Trained model accuracy: {result.accuracy:.3f}")
        print("Saved model to", args.model)
        return

    if args.command == "report":
        frame = load_telemetry(args.data)
        model_payload = load_model(args.model)
        scored = score_telemetry(frame, model_payload)
        report = build_noc_report(scored, model_payload["accuracy"])
        write_report(args.output, report)
        print(f"Wrote report to {Path(args.output)}")


if __name__ == "__main__":
    main()
