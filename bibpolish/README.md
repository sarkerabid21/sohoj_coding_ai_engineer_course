# BibPolish — Zero-Dependency LaTeX & BibTeX Submission Prep CLI

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Dependencies](https://img.shields.io/badge/Dependencies-Zero%20(Stdlib%20Only)-brightgreen)
![Domain](https://img.shields.io/badge/Domain-Academic%20Research%20%26%20CLI-orange)

**BibPolish** is an offline, zero-dependency Python CLI tool built to automate bibliography hygiene and reviewer-readiness checks for LaTeX/Overleaf manuscripts. It audits `.bib` files, cross-checks citations against `.tex` drafts, protects acronyms from BibTeX lowercasing, computes citation recency and venue analytics, and exports sorted literature matrices—all using pure Python standard libraries.

---

## Why BibPolish?

Preparing a manuscript for journal or conference submission often runs into repetitive formatting and citation bugs:
- **Broken citations (`[?]`)** where a key is cited in `main.tex` but missing from `references.bib`.
- **Unused entries** cluttering the `.bib` file without ever being cited.
- **Lowercased acronyms** (e.g., `BERT`, `CNN`, `LLM` rendering as `bert`, `cnn`, `llm` in compiled PDFs).
- **Outdated references & stale preprints** that trigger reviewer comments during peer review.

BibPolish catches and fixes these issues locally in a single command—no internet connection or `pip install` required.

---

## Key Features

- **`.tex` + `.bib` Cross-Checker:** Uses set operations to detect broken citations in `.tex` and unused entries in `.bib`.
- **Reviewer Analytics (Recency & Venue Breakdown):** Calculates the percentage of references published in the last 5 years (`2021–2026`), publication year range, and top-cited venues (`NeurIPS`, `ICLR`, `CVPR`, etc.).
- **LaTeX Acronym Protector:** Automatically wraps uppercase acronyms (`BERT`, `CNN`, `NLP`, `GPT`, `LLM`, `GAN`, `YOLO`) in `{}` inside titles to preserve capitalization.
- **Duplicate & Metadata Auditor:** Removes duplicate citation keys and case-insensitive duplicate titles, and flags missing required fields (`author`, `title`, `year`, `doi`).
- **Preprint / arXiv Warning Flag:** Flags arXiv preprints or entries missing a `journal`/`booktitle` so authors can verify if a peer-reviewed version exists.
- **Literature Review Matrix Export (`--csv`, `--md`):** Exports all clean references sorted newest-first into Excel/Notion-ready `.csv` and GitHub-ready `.md` tables.
- **CI/CD Strict Mode (`--strict`):** Exits with status code `1` if critical issues are detected—ready for GitHub Actions automation.

---

## Quick Start & Usage

Runs out of the box with Python 3.8+ (`re`, `sys`, `csv`, `json`).

```bash
# Basic audit
python BibPolish.py references.bib

# Full audit with LaTeX cross-check, CSV/Markdown export, and CI strict mode
python BibPolish.py references.bib --tex main.tex --csv --md --strict
```
*(On Windows, use `py` instead of `python` if needed.)*

### Sample Terminal Output

```text
Scanned: 18 | Clean saved: 16
Acronyms protected in: 10 entries
Duplicate keys: 1 | Duplicate titles: 1
Missing fields: 5 | Preprint warnings: 7
Recency (2021-2026): 33.3% | Range: 2012-2023
Top Venues: [('NeurIPS', 5), ('ICLR', 3), ('CVPR', 2)]
Broken citations in .tex: ['ghost_paper2026']
Unused entries in .bib: ['radford2021clip']
Exported: literature_matrix.csv
Exported: literature_matrix.md
STRICT MODE FAILED: Issues detected. Exiting with code 1.
```

### Generated Artifacts

| File | Description |
| :--- | :--- |
| `clean_references.bib` | Deduplicated BibTeX file with protected uppercase acronyms |
| `audit_report.json` | Structured JSON report with warnings, cross-check results, and reviewer analytics |
| `literature_matrix.csv` | Year-sorted literature table ready for Excel or Notion |
| `literature_matrix.md` | Year-sorted Markdown table ready for documentation or GitHub READMEs |

---

## Python Fundamentals Applied (Concept → Implementation)

Engineered strictly with core Python standard libraries to demonstrate how foundational programming concepts power real-world research tools:

| Core Concept | Implementation in `BibPolish.py` |
| :--- | :--- |
| **Control Flow (`if`/`elif`/`else`, `for`, `continue`)** | Iterates through parsed entries in `audit_bib()`, skips duplicates, and handles optional CLI flags (`--tex`, `--csv`, `--md`, `--strict`). |
| **Modular Functions & Default Parameters** | Separated into `read_file()`, `split_entries()`, `protect_acronyms()`, `parse_entry()`, `extract_tex_citations()`, `audit_bib()`, `compute_analytics()`, and `export_matrix(export_csv=False, export_md=False)`. |
| **Sets & Set Operations (`-`)** | Tracks `seen_keys` and `seen_titles` for O(1) deduplication; computes `tex_citations - seen_keys` (broken citations) and `seen_keys - tex_citations` (unused entries). |
| **Dictionaries & Lists** | Stores structured entry metadata, tallies venue frequencies via `.get()`, and builds nested JSON reports. |
| **Comprehensions** | List comprehensions filter valid `@`-prefixed BibTeX blocks and recent 5-year papers; dict comprehension normalizes field keys/values. |
| **`lambda`, `filter()`, & `sorted()`** | Uses `filter(lambda ...)` to flag missing fields and `sorted(..., key=lambda ...)` to rank top venues and sort papers by year. |
| **File Handling (Text, CSV, JSON)** | Uses `with open(...)` for `.bib`/`.tex`/`.md` I/O, `csv.DictWriter` for CSV export, and `json.dump(..., indent=4)` for structured reports. |
| **Exception Handling (`try`/`except`)** | Gracefully catches `FileNotFoundError` for invalid paths and `ValueError` for missing or non-numeric years. |
| **CLI Arguments & Exit Codes (`sys`)** | Parses positional/flag arguments via `sys.argv` and returns exit code `1` via `sys.exit(1)` in `--strict` mode. |
| **Regular Expressions (`re`)** | Splits BibTeX entries (`re.split`), extracts `\cite{...}` keys and fields (`re.findall`), parses headers (`re.search`), and wraps acronyms (`re.sub`). |

---

## Project Structure

```text
BibPolish/
├── BibPolish.py             # Core CLI engine
├── references.bib           # Sample 18-entry AI/ML BibTeX dataset
├── main.tex                 # Sample LaTeX manuscript
├── clean_references.bib     # Output: cleaned BibTeX
├── audit_report.json        # Output: structured audit & analytics report
├── literature_matrix.csv    # Output: sorted CSV table
└── literature_matrix.md     # Output: sorted Markdown table
```

---

## Future Roadmap
- Add `--prune` flag to export a minimal `submission.bib` containing only entries cited in `main.tex`.
- Add a GitHub Actions workflow template (`.github/workflows/bibpolish.yml`) for automated PR checks on LaTeX repositories.
- Support multi-file LaTeX projects (`\input{}` and `\include{}`).
