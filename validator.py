import pandas as pd
from typing import Dict, Any
from urllib.parse import urlparse


def validate_row(row: pd.Series) -> Dict[str, Any]:
    """
    Validate a single cleaned DataFrame row.

    Rules:
    - Required non-empty: title, content, url
    - URL must have scheme and netloc
    - Content length >= 120 characters
    - Published date must be present (non-null) after cleaning
    """
    errors = []
    required_fields = ["title", "content", "url"]

    for field in required_fields:
        value = row.get(field)
        if pd.isna(value) or not str(value).strip():
            errors.append(f"Missing or empty {field}")

    # URL structure
    url_val = row.get("url")
    if url_val:
        parsed = urlparse(str(url_val))
        if not parsed.scheme or not parsed.netloc:
            errors.append("Invalid URL format")

    # Content length
    content = str(row.get("content", ""))
    if len(content) < 120:
        errors.append("Content too short (<120 chars)")

    # Published date presence (after cleaning/parsing)
    if "published" in row and pd.isna(row["published"]):
        errors.append("Missing published date")

    return {"passed": not errors, "reasons": errors if errors else None}


if __name__ == "__main__":
    # Simple manual test
    data = [
        {"title": "Short", "content": "Too short", "url": "http://example.com", "published": None}
    ]
    df = pd.DataFrame(data)
    print(df.apply(validate_row, axis=1).tolist())

