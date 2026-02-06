import json
from pathlib import Path

from cleaner import clean_records
from validator import validate_records, compute_quality_report


BASE_DIR = Path(__file__).resolve().parent
INPUT_PATH = BASE_DIR / "sample_data.json"
CLEANED_OUTPUT_PATH = BASE_DIR / "cleaned_output.json"
QUALITY_REPORT_PATH = BASE_DIR / "quality_report.txt"


def load_raw_records():
    with INPUT_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


def save_cleaned_records(records):
    with CLEANED_OUTPUT_PATH.open("w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)


def save_quality_report(report_text: str):
    with QUALITY_REPORT_PATH.open("w", encoding="utf-8") as f:
        f.write(report_text)


def main():
    records = load_raw_records()
    cleaned = clean_records(records)
    validation_results = validate_records(cleaned, min_content_length=50)

    # Only write out the cleaned records that are valid
    valid_cleaned = [r["record"] for r in validation_results if r["is_valid"]]
    save_cleaned_records(valid_cleaned)

    report_text = compute_quality_report(validation_results)
    save_quality_report(report_text)


if __name__ == "__main__":
    main()

