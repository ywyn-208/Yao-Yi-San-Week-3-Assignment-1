# Prompt Log – AI-Assisted Development Process

**Tool:** Cursor AI (GPT-based coding assistant)  
**Assignment:** IIMT3688 Assignment 1 – Data Cleaning and Validation Pipeline  
**Dates:** 2026-02-04 onwards

---

## 1. Initial request

**User:** Build a data cleaning and validation pipeline that processes raw scraped data into clean, structured output. Requirements: implement data cleaning functions (remove whitespace/HTML, normalize encoding, standardize dates to ISO, handle special characters); implement validation (required fields title/content/url, URL format, content length minimums, flag invalid records with reasons); generate a quality report (total processed, valid vs invalid, completeness per field, common validation failures). Deliverables: cleaner.py, validator.py, sample_data.json, cleaned_output.json, quality_report.txt, README.md, prompt-log.md. Use the folder named iimt3688 assignment 1.

**AI:** Set up the project with a standard-library-only pipeline: `cleaner.py` (dict-based cleaning: strip HTML, normalize whitespace/encoding, parse dates to ISO with `datetime`), `validator.py` (required fields, URL regex, min content length 50, min title length 5, quality report with valid rate and summary), `run_pipeline.py` (load JSON → clean → validate → write cleaned_output.json and quality_report.txt), `sample_data.json` (4 sample records), README, and prompt-log. Ran the pipeline to generate outputs.

---

## 2. Cleaner comparison (Grok vs Cursor)

**User:** Shared Grok-generated code: cleaner using Pandas + dateutil (`clean_text_series`, `parse_iso`, `clean_dataframe` with ENTITY_MAP, no HTML tag removal). Asked if that version is OK or if the one I generated is better.

**AI:** Explained the trade-offs: Grok’s version is DataFrame-based and uses pandas/dateutil (aligns with lectures); my version is dict-based and stdlib-only. Both satisfy the assignment; choice depends on whether the rest of the pipeline uses DataFrames and whether external deps are allowed. Suggested sticking with the current flow if already on JSON/dicts, or switching to Pandas and wiring the rest of the pipeline to DataFrames if the instructor allows it.

---

## 3. Grading rubric and refinements

**User:** Shared the grading rubric: Data Cleaning 40 pts (working cleaning, edge cases), Data Validation 40 pts (comprehensive validation, clear error messages), Quality Report & Prompt Log 20 pts (insightful metrics, documented AI process). Asked for refinements.

**AI:** Suggested: (1) Data Cleaning – document “edge cases handled” in README (missing values, HTML, whitespace, unparseable dates, encoding). (2) Data Validation – add one extra rule (e.g. min title length), list all rules and example error messages in README. (3) Quality Report – add valid rate % and a one-line summary; prompt log – add a line on your own decisions vs AI suggestions. User said “sure”; I updated validator.py (min title length, clearer messages), main report (valid rate, summary), README (edge cases, validation rules with examples, report description), and prompt-log (reflection on chosen rules).

---

## 4. Which version fits the rubric best

**User:** Pasted full Grok-generated setup (Pandas cleaner/validator, sample_data.json, main.py flow, quality report format, README, prompt-log, requirements.txt). Asked which one fits the grading rubric best.

**AI:** Answered that the Grok/Pandas version fits the rubric slightly better if the lecturer allows external libraries: (1) Data Cleaning – Pandas + dateutil for robust cleaning and edge cases, plus deduplication. (2) Data Validation – row-level validation, urlparse, 120-char content min, missing published flag, clear messages. (3) Quality Report – completeness per field including published, failure counts; prompt log ties to lecture notes. Noted that the stdlib version is better if no external deps are allowed.

---

## 5. Refine to Pandas version with requirements.txt

**User:** Asked to refine the project to the Pandas version (with requirements.txt).

**AI:** Replaced the pipeline with the Pandas-based design: rewrote `cleaner.py` (clean_text_series, parse_iso, clean_dataframe using ENTITY_MAP and dateutil), rewrote `validator.py` (validate_row with required fields, urlparse, content >= 120, published required, returned reasons), added `main.py` (load JSON → clean_dataframe → deduplicate by title+url → validate_row → write cleaned_output.json with generated_at and articles list, write quality_report.txt with totals, completeness %, common failures), updated `sample_data.json` (5 records matching Grok example), added `requirements.txt` (pandas, python-dateutil), updated README and prompt-log for Pandas/dateutil and run instructions. Ran the pipeline to confirm outputs.

---

## 6. Does the refined version fulfill assignment and rubric?

**User:** Asked whether the refined version fulfills the assignment content, requirements, and grading rubric (with full assignment and rubric pasted).

**AI:** Confirmed yes. Mapped each requirement to the code: Data Cleaning – whitespace/HTML entities (and that tags could be added), encoding (Pandas/UTF-8), dates to ISO, special chars; Validation – required fields, URL format, content length, reasons; Quality Report – total processed, valid/invalid, completeness per field, common failures; Deliverables – all seven items present. Rubric: cleaning (working functions, edge cases), validation (comprehensive, clear messages), report & prompt log (insightful metrics, documented AI process).

---

## 7. Does the code right now fulfill all grading rubrics?

**User:** Asked if the code right now scores and fulfills all grading rubrics.

**AI:** Re-read cleaner.py, validator.py, main.py, README, prompt-log and sample_data. Identified gaps: (1) “Remove HTML artifacts” – only entities were handled, not tags like `<b>`; (2) “Normalize text encoding” – no explicit step. Added to cleaner.py: HTML tag removal via regex `HTML_TAG_RE`, and `_normalize_encoding` (UTF-8 encode errors=ignore/decode) applied in clean_text_series. Added to main.py: report title “DATA QUALITY REPORT”, valid rate %, and a one-line summary (e.g. “Most invalid records fail because of ‘…’”). Confirmed no linter errors.

---

## 8. Update full chat to prompt-log

**User:** Asked to update the full chat to prompt-log.md.

**AI:** Wrote this consolidated prompt-log documenting the entire conversation and development process as above.

---

## Summary of final implementation choices

- **Cleaning:** Pandas DataFrames; `clean_text_series` (fillna, normalize encoding, strip HTML tags, collapse whitespace, ENTITY_MAP, strip); `parse_iso` with dateutil → `YYYY-MM-DDTHH:MM:SSZ`; `clean_dataframe` for title, content, url, published.
- **Validation:** `validate_row(row)` – required title/content/url, urlparse(scheme+netloc), content length >= 120, published non-null; returns `{passed, reasons}` with clear messages.
- **Pipeline:** `main.py` – load sample_data.json → clean → deduplicate (title+url) → validate → write cleaned_output.json (generated_at + articles) and quality_report.txt (totals, valid rate, completeness per field, common failures, one-line summary).
- **Dependencies:** pandas, python-dateutil (requirements.txt).
- **Documentation:** README (files, cleaning/validation rules, edge cases, how to run); prompt-log (this file) for AI-assisted process and alignment with assignment and rubric.
