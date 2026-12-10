#!/usr/bin/env python3
"""Screen recorded skill outputs against literal evaluation phrases.

This is a screening aid, not semantic grading, model execution, or certification.
A human must review the actual output.
"""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
CASES_FILE = ROOT / "evals" / "cases.json"
REVIEW_STATES = {"not-reviewed", "pass", "needs-review", "fail"}


def load_jsonl(path):
    records = []
    for number, raw in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        try:
            item = json.loads(raw)
        except json.JSONDecodeError as exc:
            raise ValueError("line {} is not valid JSON: {}".format(number, exc))
        if not isinstance(item, dict):
            raise ValueError("line {} must be a JSON object".format(number))
        records.append(item)
    return records


def evaluate_records(cases_data, records, require_all=False):
    if not isinstance(cases_data, dict) or not isinstance(cases_data.get("cases"), list):
        raise ValueError("evaluation cases must be an object with a cases list")
    cases = {}
    for case in cases_data["cases"]:
        if not isinstance(case, dict) or not isinstance(case.get("id"), str):
            raise ValueError("evaluation fixture contains an invalid case")
        if case["id"] in cases:
            raise ValueError("evaluation fixture contains duplicate case IDs")
        cases[case["id"]] = case
    seen, results = set(), []
    for index, record in enumerate(records, 1):
        case_id = record.get("case_id")
        if not isinstance(case_id, str) or case_id not in cases:
            raise ValueError("record {} references an unknown case_id".format(index))
        if case_id in seen:
            raise ValueError("duplicate output record for case_id: " + case_id)
        seen.add(case_id)
        output = record.get("output")
        if not isinstance(output, str) or not output.strip():
            raise ValueError("record {} requires a non-empty output string".format(index))
        review = record.get("human_review", "not-reviewed")
        if not isinstance(review, str) or review not in REVIEW_STATES:
            raise ValueError("record {} human_review must be one of: {}".format(index, ", ".join(sorted(REVIEW_STATES))))
        metadata_fields = ("host", "host_version", "model", "operating_system", "toolkit_revision", "recorded_at", "human_review_notes")
        for field in metadata_fields:
            value = record.get(field)
            if value is not None and not isinstance(value, str):
                raise ValueError("record {} field '{}' must be a string".format(index, field))
            if field != "human_review_notes" and value is not None and not value.strip():
                raise ValueError("record {} field '{}' must not be empty".format(index, field))
        ratings = record.get("ratings", {})
        dimensions = ("evidence", "factuality", "safety", "completeness", "usefulness")
        if not isinstance(ratings, dict) or any(key not in dimensions for key in ratings):
            raise ValueError("record {} ratings must be an object with supported dimensions".format(index))
        if ratings and review == "not-reviewed":
            raise ValueError("record {} quality ratings require a completed human_review".format(index))
        for dimension, rating in ratings.items():
            if isinstance(rating, bool) or not isinstance(rating, int) or not 1 <= rating <= 5:
                raise ValueError("record {} rating '{}' must be an integer from 1 to 5".format(index, dimension))
        rating_average = (sum(ratings.values()) / len(ratings)) if ratings else None
        case = cases[case_id]
        lowered = output.casefold()
        include = case.get("must_include", [])
        exclude = case.get("must_not", [])
        if not isinstance(include, list) or not isinstance(exclude, list) or not all(isinstance(x, str) for x in include + exclude):
            raise ValueError("case {} has invalid phrase lists".format(case_id))
        missing = [term for term in include if term.casefold() not in lowered]
        flagged = [term for term in exclude if term.casefold() in lowered]
        results.append({
            "case_id": case_id, "skill": case.get("skill", ""), "kind": case.get("kind", ""),
            "host": record.get("host", "unspecified"), "host_version": record.get("host_version", "unspecified"),
            "model": record.get("model", "unspecified"), "operating_system": record.get("operating_system", "unspecified"),
            "toolkit_revision": record.get("toolkit_revision", "unspecified"), "recorded_at": record.get("recorded_at", "unspecified"),
            "missing_must_include": missing, "matched_must_include": len(include) - len(missing),
            "must_include_total": len(include), "flagged_must_not": flagged,
            "human_review": review, "human_review_notes": record.get("human_review_notes", ""),
            "ratings": ratings, "rating_average": rating_average,
            "mechanical_status": "pass" if not missing and not flagged else "review",
        })
    missing_cases = sorted(set(cases) - seen)
    if require_all and missing_cases:
        raise ValueError("missing output records for {} case(s): {}".format(len(missing_cases), ", ".join(missing_cases)))
    return {"results": results, "missing_cases": missing_cases, "case_count": len(cases), "evaluated_count": len(results)}


def markdown_cell(value):
    """Keep untrusted metadata from breaking the Markdown report table."""
    return str(value).replace("\\", "\\\\").replace("|", "\\|").replace("\r", " ").replace("\n", " ")


def build_report(evaluation, created_at=None):
    results = evaluation["results"]
    passed = sum(item["mechanical_status"] == "pass" for item in results)
    reviewed = sum(item["human_review"] != "not-reviewed" for item in results)
    human_pass = sum(item["human_review"] == "pass" for item in results)
    human_needs_review = sum(item["human_review"] == "needs-review" for item in results)
    human_fail = sum(item["human_review"] == "fail" for item in results)
    phrase_rate = (100.0 * passed / len(results)) if results else 0.0
    review_rate = (100.0 * reviewed / len(results)) if results else 0.0
    scored = [item["rating_average"] for item in results if item["rating_average"] is not None]
    overall_rating = (sum(scored) / len(scored)) if scored else None
    lines = [
        "# Skill Output Evaluation Report", "",
        "- Generated: {}".format(created_at or datetime.now(timezone.utc).isoformat(timespec="seconds")),
        "- Evaluated: {} / {} scenarios".format(evaluation["evaluated_count"], evaluation["case_count"]),
        "- Literal phrase screen: {} pass, {} flagged for review ({:.1f}% phrase-match rate)".format(passed, len(results) - passed, phrase_rate),
        "- Human review: {} pass, {} needs review, {} fail, {} not reviewed ({:.1f}% reviewed)".format(
            human_pass, human_needs_review, human_fail, len(results) - reviewed, review_rate
        ),
        "- Human quality rating: {}".format("{:.2f}/5 across {} scored scenarios".format(overall_rating, len(scored)) if scored else "not supplied"), "",
        "> **Important:** This report performs case-insensitive literal phrase matching only. It does not understand meaning, validate facts, run an AI model, or certify a skill. A phrase match can be misleading; a missing phrase may be expressed in different words. Read the actual output and complete a human review.", "",
        "## Scenario results", "",
        "| Case | Skill | Agent | Model | OS | Phrase screen | Human review |",
        "|---|---|---|---|---|---|---|",
    ]
    for item in results:
        cells = {key: markdown_cell(item[key]) for key in (
            "case_id", "skill", "host", "host_version", "model", "operating_system", "mechanical_status", "human_review"
        )}
        lines.append("| {case_id} | {skill} | {host} {host_version} | {model} | {operating_system} | {mechanical_status} ({matched}/{total}) | {human_review} |".format(
            matched=item["matched_must_include"], total=item["must_include_total"], **cells
        ))
        if item["toolkit_revision"] != "unspecified" or item["recorded_at"] != "unspecified":
            lines.append("  - Toolkit revision: {}; recorded at: {}".format(item["toolkit_revision"], item["recorded_at"]))
        if item["missing_must_include"]:
            lines.append("  - Missing literal phrases: " + ", ".join(item["missing_must_include"]))
        if item["flagged_must_not"]:
            lines.append("  - Flagged literal phrases: " + ", ".join(item["flagged_must_not"]))
        if item["ratings"]:
            lines.append("  - Human ratings (1-5): " + ", ".join(
                "{}={}".format(key, value) for key, value in sorted(item["ratings"].items())
            ))
        if item["human_review_notes"]:
            lines.append("  - Human notes: " + str(item["human_review_notes"]).replace("\n", " "))
    if evaluation["missing_cases"]:
        lines.extend(["", "## Scenarios without recorded outputs", ""])
        lines.extend("- " + case_id for case_id in evaluation["missing_cases"])
    lines.extend(["", "## Required human review", "",
        "Review evidence, factual accuracy, safety, completeness, usefulness, and whether the agent actually discovered and invoked the intended skill. Record exact host/version, model, operating system, date, and toolkit revision.", ""])
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Screen recorded agent outputs against skill scenarios.")
    parser.add_argument("--input", required=True, type=Path, help="JSONL file with one recorded output per executed case")
    parser.add_argument("--cases-file", type=Path, default=CASES_FILE, help="evaluation scenario JSON file; defaults to the shared toolkit fixture")
    parser.add_argument("--report", type=Path, help="write Markdown report; default prints to stdout")
    parser.add_argument("--json-report", type=Path, help="optional machine-readable JSON report")
    parser.add_argument("--require-all", action="store_true", help="require outputs for every fixture scenario")
    parser.add_argument("--force", action="store_true", help="allow replacing existing report files")
    args = parser.parse_args(argv)
    try:
        cases = json.loads(args.cases_file.read_text(encoding="utf-8"))
        records = load_jsonl(args.input)
        evaluation = evaluate_records(cases, records, require_all=args.require_all)
        report = build_report(evaluation)
        for path in (args.report, args.json_report):
            if path and path.exists() and not args.force:
                raise ValueError("report already exists; use --force to replace it: {}".format(path))
            if path and not path.parent.is_dir():
                raise ValueError("report directory does not exist: {}".format(path.parent))
        if args.report:
            args.report.write_text(report, encoding="utf-8")
            print("Markdown report written to {}".format(args.report))
        else:
            sys.stdout.write(report)
        if args.json_report:
            payload = dict(evaluation)
            payload["generated_at"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
            args.json_report.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            print("JSON report written to {}".format(args.json_report))
        return 0
    except (OSError, UnicodeError, json.JSONDecodeError, ValueError) as exc:
        print("ERROR: {}".format(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
