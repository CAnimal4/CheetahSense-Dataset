import csv
import sys
from pathlib import Path

ALLOWED_LABELS = {"resting", "hunting", "distress"}
REQUIRED_COLUMNS = ["filename", "label", "contributor", "notes", "confidence", "predicted_label", "created_utc"]


def validate_row(idx: int, row: dict):
    missing = [col for col in REQUIRED_COLUMNS if col not in row]
    if missing:
        raise ValueError(f"Row {idx}: missing columns {missing}")
    if row["label"] not in ALLOWED_LABELS:
        raise ValueError(f"Row {idx}: invalid label {row['label']}")
    try:
        conf = float(row["confidence"])
    except ValueError:
        raise ValueError(f"Row {idx}: confidence not a float")
    if conf < 0.0 or conf > 1.0:
        raise ValueError(f"Row {idx}: confidence out of range")
    if not row["filename"].startswith("pending/"):
        raise ValueError(f"Row {idx}: filename must live under pending/")


def main():
    labels_path = Path("labels.csv")
    if not labels_path.exists():
        raise FileNotFoundError("labels.csv not found")
    with labels_path.open("r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != REQUIRED_COLUMNS:
            raise ValueError(f"Header mismatch. Expected {REQUIRED_COLUMNS}, got {reader.fieldnames}")
        for idx, row in enumerate(reader, start=1):
            validate_row(idx, row)
    print("labels.csv validation passed.")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # noqa: BLE001
        print(f"Validation failed: {exc}")
        sys.exit(1)
