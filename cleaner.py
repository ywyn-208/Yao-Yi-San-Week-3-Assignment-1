import re
from dateutil import parser
import pandas as pd

ENTITY_MAP = {
    "&nbsp;": " ",
    "&amp;": "&",
    "&lt;": "<",
    "&gt;": ">",
}


def clean_text_series(series: pd.Series) -> pd.Series:
    """
    Normalise a text Series by:
    - filling missing values with empty strings
    - casting to string
    - collapsing multiple whitespace characters
    - replacing common HTML entities
    - stripping leading/trailing spaces
    """
    series = series.fillna("").astype(str)
    series = series.str.replace(r"\s+", " ", regex=True)
    for entity, repl in ENTITY_MAP.items():
        series = series.str.replace(entity, repl)
    return series.str.strip()


def parse_iso(date_value):
    """
    Parse a date value into an ISO 8601 datetime string.
    Returns None if the value is missing or cannot be parsed.
    """
    if not date_value:
        return None
    try:
        parsed = parser.parse(str(date_value))
        return parsed.strftime("%Y-%m-%dT%H:%M:%SZ")
    except (ValueError, TypeError):
        return None


def clean_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """
    Apply cleaning rules to a DataFrame of scraped articles.

    Expected columns:
    - title
    - content
    - url
    - published
    """
    if "title" in df.columns:
        df["title"] = clean_text_series(df["title"])
    if "content" in df.columns:
        df["content"] = clean_text_series(df["content"])
    if "published" in df.columns:
        df["published"] = df["published"].map(parse_iso)
    if "url" in df.columns:
        df["url"] = df["url"].fillna("").astype(str).str.strip()
    return df


if __name__ == "__main__":
    # Simple manual test example (not used in the main pipeline)
    sample_df = pd.DataFrame(
        [
            {
                "title": "Test &amp; Title&nbsp;",
                "content": "Content   with   spaces\nand <b>HTML</b>.",
                "url": " https://example.com/test ",
                "published": "Jan 1, 2026",
            }
        ]
    )
    print(clean_dataframe(sample_df))

