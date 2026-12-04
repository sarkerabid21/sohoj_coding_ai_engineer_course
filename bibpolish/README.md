# BibPolish — Zero-Dependency LaTeX & BibTeX Submission Prep CLI

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Dependencies](https://img.shields.io/badge/Dependencies-Zero%20(Stdlib%20Only)-brightgreen)
![Domain](https://img.shields.io/badge/Domain-Academic%20Research%20%26%20CLI-orange)
![Status](https://img.shields.io/badge/Status-Production--Ready-success)

**BibPolish** is an offline, zero-dependency Python CLI tool designed to automate bibliography hygiene, citation cross-checking, and reviewer-readiness analytics for LaTeX/Overleaf manuscripts. Built entirely with Python's standard library (`re`, `sys`, `csv`, `json`), it transforms messy `.bib` files into submission-ready bibliographies and structured literature matrices in a single command.

---

## Problem Statement

Preparing academic papers in LaTeX/Overleaf frequently introduces subtle bibliography errors that delay submission or trigger peer-review criticism:
- **Broken citations (`[?]`)** when a key is cited in `main.tex` but missing from `references.bib`.
- **Unused clutter** in `.bib` files that never appears in the manuscript.
- **Lowercased acronyms** (e.g., `BERT`, `CNN`, `LLM` rendering as `bert`, `cnn`, `llm` in compiled PDFs).
- **Duplicate entries, missing DOIs, and stale arXiv preprints** that reduce reference quality.
- **Outdated reference lists** where reviewers flag a low percentage of recent publications.

**BibPolish** detects and resolves these issues locally—no internet connection, API keys, or `pip install` required.

---

## Core Features

- **`.tex` + `.bib` Cross-Checker:** Detects broken citations in `.tex` and unused entries in `.bib` via mathematical set operations.
- **Reviewer Analytics (Recency & Venue Breakdown):** Computes the percentage of papers published in the last 5 years (`2021–2026`), publication year range, and top-cited venues (`NeurIPS`, `ICLR`, `CVPR`, etc.).
- **LaTeX Acronym Protector:** Automatically wraps uppercase acronyms (`BERT`, `CNN`, `NLP`, `GPT`, `LLM`, `GAN`, `YOLO`) in `{}` inside titles to preserve capitalization.
- **Duplicate & Metadata Auditor:** Eliminates duplicate citation keys and case-insensitive duplicate titles, and flags missing required fields (`author`, `title`, `year`, `doi`).
- **Preprint / arXiv Warning Flag:** Highlights arXiv preprints or entries missing a `journal`/`booktitle` so authors can check for peer-reviewed versions.
- **Literature Review Matrix Export (`--csv`, `--md`):** Exports all clean references sorted newest-first into Excel/Notion-ready `.csv` and GitHub-ready `.md` tables.
- **CI/CD Strict Mode (`--strict`):** Exits with status code `1` if critical issues are found—ready for GitHub Actions automation.

---

## Quick Start & CLI Usage

Requires only **Python 3.8+**. No external dependencies.

```bash
# Basic bibliography audit
python BibPolish.py references.bib

# Full audit: LaTeX cross-check + CSV/Markdown export + CI strict mode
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

### Generated Output Files

| Artifact | Purpose |
| :--- | :--- |
| `clean_references.bib` | Deduplicated BibTeX file with protected uppercase acronyms |
| `audit_report.json` | Structured JSON report containing warnings, cross-check results, and reviewer analytics |
| `literature_matrix.csv` | Year-sorted literature table ready for Excel or Notion |
| `literature_matrix.md` | Year-sorted Markdown table ready for documentation or GitHub READMEs |

---

## Engineering Architecture: Python Concepts Applied

This project was deliberately engineered using **100% core Python fundamentals** (Class 3 & Class 4 curriculum) to demonstrate how foundational constructs power real-world research software.

### Part 1: Control Flow, Functions & Data Structures (Class 3)

| Concept | Exact Implementation in `BibPolish.py` |
| :--- | :--- |
| **Conditional Statements (`if`/`elif`/`else`, Ternary)** | Branches on CLI flags (`--tex`, `--csv`, `--md`, `--strict`), validates parsed entries, and uses inline ternary expressions (e.g., `"arXiv preprint detected" if is_arxiv else "Missing journal/booktitle"`). |
| **Loops & Control (`for`, `continue`)** | Iterates through raw BibTeX entries in `audit_bib()` and skips duplicate keys/titles cleanly using `continue`. |
| **Modular Functions & Default Parameters** | Structured into single-responsibility functions: `read_file()`, `split_entries()`, `protect_acronyms()`, `parse_entry()`, `extract_tex_citations()`, `audit_bib(entries, tex_citations=None)`, `compute_analytics()`, and `export_matrix(export_csv=False, export_md=False)`. |
| **Lists** | Accumulates `clean_entries`, `parsed_clean`, `years`, and structured warning logs (`duplicate_keys`, `missing_field_issues`, `preprint_warnings`). |
| **Sets & Set Operations (`-`)** | Uses `seen_keys` and `seen_titles` for $O(1)$ deduplication; computes `tex_citations - seen_keys` (broken citations) and `seen_keys - tex_citations` (unused entries). |
| **Dictionaries & Safe Lookup (`.get()`)** | Stores parsed BibTeX metadata, counts venue frequencies via `venue_counts.get(venue, 0) + 1`, provides `"N/A"` fallbacks for missing DOIs, and structures the nested JSON report. |
| **List & Dict Comprehensions** | Filters valid `@`-prefixed BibTeX blocks (`[entry.strip() for entry in raw_entries if ...]`), extracts recent 5-year papers (`[y for y in years if y >= recent_cutoff]`), and normalizes field key-value pairs (`{k.lower(): v.strip() for k, v in field_matches}`). |

### Part 2: File I/O, Regex, Functional Tools & CLI Engineering (Class 4)

| Concept | Exact Implementation in `BibPolish.py` |
| :--- | :--- |
| **Text File I/O (`with open`)** | Safely reads `.bib` and `.tex` inputs and writes `clean_references.bib` and `literature_matrix.md` with UTF-8 encoding. |
| **CSV Handling (`csv.DictWriter`)** | Generates `literature_matrix.csv` with structured headers (`Year`, `Key`, `Author`, `Title`, `Venue`, `DOI`). |
| **JSON Serialization (`json.dump`)** | Exports the complete audit summary and reviewer analytics to `audit_report.json` with `indent=4` formatting. |
| **Regular Expressions (`re`)** | Splits entries (`re.split`), extracts headers (`re.search`), parses BibTeX fields & `\cite{...}` groups (`re.findall`), and protects uppercase acronyms (`re.sub` with lookarounds). |
| **Functional Tools (`lambda`, `filter`, `sorted`)** | Uses `filter(lambda req: ..., REQUIRED_FIELDS)` to detect missing fields and `sorted(..., key=lambda x: x[1], reverse=True)` to rank top venues and sort papers newest-first. |
| **Exception Handling (`try`/`except`)** | Catches `FileNotFoundError` for invalid file paths and `ValueError` for missing or non-numeric publication years during analytics and sorting. |
| **CLI Arguments & Exit Codes (`sys`)** | Parses positional arguments and optional flags via `sys.argv` and returns exit code `1` via `sys.exit(1)` in `--strict` mode for CI/CD integration. |

---

## Project Structure

```text
BibPolish/
├── BibPolish.py             # Core CLI engine
├── references.bib           # Sample 18-entry AI/ML BibTeX dataset
├── main.tex                 # Sample LaTeX manuscript for cross-checking
├── clean_references.bib     # Generated: deduplicated & acronym-protected BibTeX
├── audit_report.json        # Generated: structured audit & reviewer analytics
├── literature_matrix.csv    # Generated: year-sorted CSV table
├── literature_matrix.md     # Generated: year-sorted Markdown table
├── .gitignore               # Ignores Python cache and local editor files
└── README.md                # Project documentation
```

---

## Future Roadmap

- Add a `--prune` flag to export a minimal `submission.bib` containing only entries cited in `main.tex`.
- Add a GitHub Actions workflow template (`.github/workflows/bibpolish.yml`) for automated PR checks on LaTeX repositories.
- Support multi-file LaTeX projects using `\input{}` and `\include{}`.
