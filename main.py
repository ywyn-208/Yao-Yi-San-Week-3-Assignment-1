import json
import time
from collections import Counter

import pandas as pd

from cleaner import clean_dataframe
from validator import validate_row


def load_articles(path: str) -> pd.DataFrame:
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return pd.DataFrame(data)


def main():
    df = load_articles("sample_data.json")

    # Clean
    df_clean = clean_dataframe(df.copy())

    # Deduplicate based on title + url
    if {"title", "url"}.issubset(df_clean.columns):
        df_clean = df_clean.drop_duplicates(subset=["title", "url"], keep="first")

    # Validate row-by-row
    validations = df_clean.apply(validate_row, axis=1)
    df_clean["validation_passed"] = [v["passed"] for v in validations]
    df_clean["validation_reasons"] = [v["reasons"] for v in validations]

    # Filter valid rows
    df_valid = df_clean[df_clean["validation_passed"]].drop(
        columns=["validation_passed", "validation_reasons"]
    )

    # Save cleaned valid output
    payload = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "articles": df_valid.to_dict(orient="records"),
    }
    with open("cleaned_output.json", "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=4)

    # Generate quality report
    total_processed = len(df)
    valid_count = len(df_valid)
    invalid_count = total_processed - valid_count

    completeness = df.notna().mean() * 100
    completeness_str = "\n".join(
        [f"{col}: {perc:.2f}%" for col, perc in completeness.items()]
    )

    failure_reasons = []
    for reasons in df_clean[~df_clean["validation_passed"]]["validation_reasons"]:
        if reasons:
            failure_reasons.extend(reasons)
    failure_counts = Counter(failure_reasons)
    common_failures = "\n".join(
        [f"{reason}: {count}" for reason, count in failure_counts.items()]
    )

    report = f"""Total records processed: {total_processed}
Valid records: {valid_count}
Invalid records: {invalid_count}

Completeness percentage per field:
{completeness_str}

Common validation failures:
{common_failures}
"""

    with open("quality_report.txt", "w", encoding="utf-8") as f:
        f.write(report)

    print(report)


if __name__ == "__main__":
    main()

