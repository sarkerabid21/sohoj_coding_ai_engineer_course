import csv
import json
import re
import sys

REQUIRED_FIELDS = ["author", "title", "year", "doi"]
CURRENT_YEAR = 2026


def read_file(filepath):
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print(f"Error: File '{filepath}' not found.")
        sys.exit(1)


def split_entries(content):
    raw_entries = re.split(r"\n(?=@\w+\s*\{)", content.strip())
    return [entry.strip() for entry in raw_entries if entry.strip().startswith("@")]


def protect_acronyms(entry_text):
    def replacer(match):
        prefix, title_body, suffix = match.group(1), match.group(2), match.group(3)
        protected = re.sub(r"(?<!\{)\b([A-Z]{2,})\b(?!\})", r"{\1}", title_body)
        return f"{prefix}{protected}{suffix}"

    return re.sub(r"(title\s*=\s*\{)(.*)(\})", replacer, entry_text, flags=re.IGNORECASE)


def parse_entry(entry_text):
    header_match = re.search(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", entry_text)
    if not header_match:
        return None

    entry_type = header_match.group(1).lower()
    cite_key = header_match.group(2).strip()

    field_matches = re.findall(r"(\w+)\s*=\s*[\{\"]([^\}\"]+)[\}\"]", entry_text)
    fields = {k.lower(): v.strip() for k, v in field_matches}

    return {
        "type": entry_type,
        "key": cite_key,
        "fields": fields,
        "raw": protect_acronyms(entry_text)
    }


def extract_tex_citations(tex_content):
    matches = re.findall(r"\\cite\w*\{([^}]+)\}", tex_content)
    cited = set()
    for group in matches:
        for key in group.split(","):
            if key.strip():
                cited.add(key.strip())
    return cited


def audit_bib(entries, tex_citations=None):
    seen_keys = set()
    seen_titles = set()

    clean_entries = []
    parsed_clean = []
    duplicate_keys = []
    duplicate_titles = []
    missing_field_issues = []
    preprint_warnings = []
    acronyms_protected_count = 0

    for raw_entry in entries:
        parsed = parse_entry(raw_entry)
        if not parsed:
            continue

        if parsed["raw"] != raw_entry:
            acronyms_protected_count += 1

        key = parsed["key"]
        fields = parsed["fields"]
        norm_title = re.sub(r"[{}]", "", fields.get("title", "")).lower().strip()

        if key in seen_keys:
            duplicate_keys.append(key)
            continue

        if norm_title and norm_title in seen_titles:
            duplicate_titles.append({"key": key, "title": fields["title"]})
            continue

        seen_keys.add(key)
        if norm_title:
            seen_titles.add(norm_title)

        missing = list(filter(lambda req: req not in fields or not fields[req], REQUIRED_FIELDS))
        if missing:
            missing_field_issues.append({"key": key, "missing": missing})

        venue = fields.get("journal", "") or fields.get("booktitle", "")
        is_arxiv = "arxiv" in raw_entry.lower()
        if is_arxiv or not venue:
            preprint_warnings.append({
                "key": key,
                "reason": "arXiv preprint detected" if is_arxiv else "Missing journal/booktitle"
            })

        clean_entries.append(parsed["raw"])
        parsed_clean.append(parsed)

    broken_citations = []
    unused_entries = []
    if tex_citations is not None:
        broken_citations = sorted(tex_citations - seen_keys)
        unused_entries = sorted(seen_keys - tex_citations)

    report = {
        "total_entries_scanned": len(entries),
        "clean_entries_saved": len(clean_entries),
        "acronyms_protected_entries": acronyms_protected_count,
        "duplicate_keys_removed": duplicate_keys,
        "duplicate_titles_removed": duplicate_titles,
        "entries_with_missing_fields": missing_field_issues,
        "preprint_warnings": preprint_warnings,
        "broken_citations_in_tex": broken_citations,
        "unused_entries_in_bib": unused_entries
    }
    return clean_entries, parsed_clean, report


def compute_analytics(parsed_clean):
    years = []
    venue_counts = {}

    for item in parsed_clean:
        f = item["fields"]

        try:
            y = int(f.get("year", ""))
            years.append(y)
        except ValueError:
            pass

        venue = f.get("journal") or f.get("booktitle") or "Preprint/Unknown"
        if "arxiv" in venue.lower():
            venue = "arXiv (Preprint)"
        venue_counts[venue] = venue_counts.get(venue, 0) + 1

    recent_cutoff = CURRENT_YEAR - 5
    recent_papers = [y for y in years if y >= recent_cutoff]
    recent_pct = round((len(recent_papers) / len(years)) * 100, 1) if years else 0.0

    top_venues = dict(sorted(venue_counts.items(), key=lambda x: x[1], reverse=True))

    return {
        "papers_with_valid_year": len(years),
        "oldest_year": min(years) if years else None,
        "newest_year": max(years) if years else None,
        f"recent_5yr_count ({recent_cutoff}-{CURRENT_YEAR})": len(recent_papers),
        f"recent_5yr_percentage ({recent_cutoff}-{CURRENT_YEAR})": f"{recent_pct}%",
        "venue_breakdown": top_venues
    }


def export_matrix(parsed_clean, export_csv=False, export_md=False):
    def get_year(item):
        try:
            return int(item["fields"].get("year", 0))
        except ValueError:
            return 0

    sorted_items = sorted(parsed_clean, key=get_year, reverse=True)
    rows = []
    for item in sorted_items:
        f = item["fields"]
        rows.append({
            "Year": f.get("year", "N/A"),
            "Key": item["key"],
            "Author": f.get("author", "N/A"),
            "Title": re.sub(r"[{}]", "", f.get("title", "N/A")),
            "Venue": f.get("journal", f.get("booktitle", "Preprint/Unknown")),
            "DOI": f.get("doi", "N/A")
        })

    if export_csv:
        with open("literature_matrix.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["Year", "Key", "Author", "Title", "Venue", "DOI"])
            writer.writeheader()
            writer.writerows(rows)
        print("Exported: literature_matrix.csv")

    if export_md:
        with open("literature_matrix.md", "w", encoding="utf-8") as f:
            f.write("| Year | Key | Author | Title | Venue | DOI |\n")
            f.write("| --- | --- | --- | --- | --- | --- |\n")
            for r in rows:
                f.write(f"| {r['Year']} | `{r['Key']}` | {r['Author']} | {r['Title']} | {r['Venue']} | {r['DOI']} |\n")
        print("Exported: literature_matrix.md")


def main():
    args = sys.argv[1:]
    if not args or args[0].startswith("-"):
        print("Usage: python BibPolish.py <file.bib> [--tex <file.tex>] [--csv] [--md] [--strict]")
        sys.exit(1)

    bib_file = args[0]
    tex_file = None
    if "--tex" in args:
        idx = args.index("--tex")
        if idx + 1 < len(args):
            tex_file = args[idx + 1]

    export_csv = "--csv" in args
    export_md = "--md" in args
    strict_mode = "--strict" in args

    entries = split_entries(read_file(bib_file))
    tex_citations = extract_tex_citations(read_file(tex_file)) if tex_file else None

    clean_entries, parsed_clean, report = audit_bib(entries, tex_citations)
    report["reviewer_analytics"] = compute_analytics(parsed_clean)

    with open("clean_references.bib", "w", encoding="utf-8") as f:
        f.write("\n\n".join(clean_entries) + "\n")

    with open("audit_report.json", "w", encoding="utf-8") as f:
        json.dump(report, f, indent=4)

    print(f"Scanned: {report['total_entries_scanned']} | Clean saved: {report['clean_entries_saved']}")
    print(f"Acronyms protected in: {report['acronyms_protected_entries']} entries")
    print(f"Duplicate keys: {len(report['duplicate_keys_removed'])} | Duplicate titles: {len(report['duplicate_titles_removed'])}")
    print(f"Missing fields: {len(report['entries_with_missing_fields'])} | Preprint warnings: {len(report['preprint_warnings'])}")

    analytics = report["reviewer_analytics"]
    cutoff = CURRENT_YEAR - 5
    print(f"Recency ({cutoff}-{CURRENT_YEAR}): {analytics[f'recent_5yr_percentage ({cutoff}-{CURRENT_YEAR})']} | Range: {analytics['oldest_year']}-{analytics['newest_year']}")
    print(f"Top Venues: {list(analytics['venue_breakdown'].items())[:3]}")

    if tex_file:
        print(f"Broken citations in .tex: {report['broken_citations_in_tex']}")
        print(f"Unused entries in .bib: {report['unused_entries_in_bib']}")

    if export_csv or export_md:
        export_matrix(parsed_clean, export_csv=export_csv, export_md=export_md)

    has_issues = any([
        report["duplicate_keys_removed"],
        report["duplicate_titles_removed"],
        report["entries_with_missing_fields"],
        report["broken_citations_in_tex"]
    ])
    if strict_mode and has_issues:
        print("STRICT MODE FAILED: Issues detected. Exiting with code 1.")
        sys.exit(1)


if __name__ == "__main__":
    main()