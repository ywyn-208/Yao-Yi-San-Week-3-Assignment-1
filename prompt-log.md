## Prompt Log (AI‑Assisted Development)

Tool: Cursor AI (GPT‑based coding assistant)  
Date: 2026‑02‑04  
Assignment: Data Cleaning and Validation Pipeline (IIMT3688 – Assignment 1)

### High‑Level Prompts / Steps

1. **Initial specification**
   - I provided the assignment requirements: build a data cleaning and validation pipeline, with specific rules for cleaning, validation, and a quality report, and a list of required deliverable files.

2. **Project bootstrap**
   - Prompted Cursor AI to set up a Python project in the `iimt3688 assignment 1` folder with:
     - `cleaner.py` (Pandas‑based cleaning)
     - `validator.py` (Pandas row‑level validation)
     - `main.py` (orchestration script)
     - `sample_data.json`
     - `README.md`
     - `prompt-log.md`
     - `requirements.txt`

3. **Cleaning logic (`cleaner.py`)**
   - Asked for a DataFrame‑oriented cleaner that:
     - Normalises whitespace in text columns.
     - Replaces common HTML entities (e.g. `&amp;`, `&nbsp;`).
     - Standardises mixed date formats in a `published` column to ISO 8601 using `dateutil.parser`.
     - Trims and normalises the `url` column.

4. **Validation logic (`validator.py`)**
   - Requested a `validate_row` function that:
     - Checks required non‑empty fields (`title`, `content`, `url`).
     - Validates URLs using `urllib.parse.urlparse` (scheme + netloc).
     - Enforces a minimum content length of 120 characters (as per lecture examples).
     - Flags missing `published` dates after cleaning.
     - Returns a `passed` flag and a list of human‑readable reasons.

5. **Pipeline wiring (`main.py`)**
   - Asked Cursor AI to connect the pieces using Pandas:
     - Load `sample_data.json` into a DataFrame.
     - Run `clean_dataframe`.
     - Deduplicate rows based on `title` + `url`.
     - Apply `validate_row` across all rows.
     - Filter valid rows and export them to `cleaned_output.json` with a `generated_at` timestamp.
     - Compute completeness percentages and common validation failures and write them to `quality_report.txt`.

6. **Documentation**
   - Requested a short `README.md` explaining:
     - The purpose of the project.
     - The cleaning and validation rules (with explicit thresholds and edge cases).
     - How to install dependencies and run `python main.py`.

### Notes

- The implementation intentionally uses `pandas` and `python-dateutil` because they were discussed in lectures for data cleaning and date parsing.
- Validation thresholds (especially the 120 character content minimum) are chosen to mirror the lecture examples and to satisfy the “data quality” requirements.
- I reviewed and accepted the AI‑generated structure, but I made conscious decisions about which rules to include (e.g. minimum content length, required published date, deduplication criteria) and documented them in the README so they align with the grading rubric.

