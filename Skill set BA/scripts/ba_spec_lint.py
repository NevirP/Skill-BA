#!/usr/bin/env python3
"""Lightweight review prompts for Markdown BA specifications."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


PLACEHOLDERS = re.compile(
    r"\b(TODO|TBD|TBC|FIXME|not provided|chưa xác định|chờ confirm)\b|\[(?:Feature name|Title|Name)\]",
    re.IGNORECASE,
)

VAGUE_PHRASES = {
    "works correctly": "Replace with an observable expected result.",
    "handles properly": "Define the exact system response.",
    "as expected": "State the expected value or behavior.",
    "logic hiện tại": "Name or reference the exact approved logic.",
    "xử lý phù hợp": "Define the concrete handling rule.",
    "user-friendly": "Define the user, task, and measurable usability outcome.",
    "real-time": "Define the maximum latency and measurement boundary.",
    "near real-time": "Define the maximum latency and measurement boundary.",
    "seamless": "Define the observable transition or failure behavior.",
    "robust": "Define the failure conditions and required recovery.",
    "fast": "Define the action, load, percentile, and response-time threshold.",
}

FORMAL_SECTIONS = {
    "scope": ("scope", "phạm vi"),
    "business rules": ("business rule", "business rules", "quy tắc nghiệp vụ"),
    "acceptance criteria": ("acceptance criteria", "tiêu chí nghiệm thu"),
    "open questions": ("open question", "open questions", "câu hỏi mở"),
}

ID_PATTERN = re.compile(
    r"\b(?:REQ|BR|AC|UC|FR|NFR|OBJ|RISK|DEC|TC|MET)-\d+(?:\.\d+)*\b",
    re.IGNORECASE,
)


def normalize_heading(value: str) -> str:
    value = re.sub(r"^#+\s*", "", value).strip().lower()
    value = re.sub(r"^\d+(?:\.\d+)*[.)-]?\s*", "", value)
    return re.sub(r"\s+", " ", value)


def lint(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    findings: list[str] = []

    headings = [
        (number, normalize_heading(line))
        for number, line in enumerate(lines, start=1)
        if re.match(r"^#{1,6}\s+\S", line)
    ]
    heading_names = [name for _, name in headings]

    if not headings:
        findings.append("ERROR: No Markdown headings found.")

    duplicates: dict[str, list[int]] = {}
    for number, name in headings:
        duplicates.setdefault(name, []).append(number)
    for name, numbers in duplicates.items():
        if len(numbers) > 1 and name not in {"success", "open questions"}:
            findings.append(
                f"WARN: Repeated heading '{name}' at lines "
                + ", ".join(map(str, numbers))
                + "."
            )

    for match in PLACEHOLDERS.finditer(text):
        line = text.count("\n", 0, match.start()) + 1
        findings.append(f"WARN: Unresolved placeholder '{match.group(0)}' at line {line}.")

    lowered = text.lower()
    for phrase, guidance in VAGUE_PHRASES.items():
        if phrase in lowered:
            findings.append(f"WARN: Vague phrase '{phrase}'. {guidance}")

    if len(lines) >= 60:
        for label, aliases in FORMAL_SECTIONS.items():
            if not any(any(alias in heading for alias in aliases) for heading in heading_names):
                findings.append(f"WARN: Formal draft has no '{label}' section.")

    seen_ids: dict[str, list[int]] = {}
    for number, line in enumerate(lines, start=1):
        for match in ID_PATTERN.finditer(line):
            seen_ids.setdefault(match.group(0).upper(), []).append(number)
    for item_id, numbers in seen_ids.items():
        unique_lines = sorted(set(numbers))
        if len(unique_lines) > 1:
            findings.append(
                f"INFO: ID '{item_id}' appears on multiple lines "
                + ", ".join(map(str, unique_lines))
                + "; confirm this is traceability rather than accidental duplication."
            )

    has_formula_language = bool(
        re.search(r"\b(formula|công thức|calculate|calculation|tính toán)\b", lowered)
    )
    if has_formula_language and not re.search(r"[=+\-*/]|```text", text):
        findings.append(
            "WARN: Calculation language found without an explicit expression or derivation."
        )

    has_ac = any(
        "acceptance criteria" in heading or "tiêu chí nghiệm thu" in heading
        for heading in heading_names
    )
    if has_ac:
        for keyword in ("given", "when", "then"):
            if not re.search(rf"\b{keyword}\b", lowered):
                findings.append(f"WARN: Acceptance criteria do not contain '{keyword.title()}'.")

    if re.search(r"\b(today|hôm nay)\b", lowered) and not re.search(
        r"\b(timezone|time zone|múi giờ)\b", lowered
    ):
        findings.append("WARN: 'Today' is used without a timezone/day-boundary definition.")

    nfr_terms = re.search(
        r"\b(performance|availability|scalability|reliability|response time|"
        r"hiệu năng|sẵn sàng|mở rộng|độ tin cậy)\b",
        lowered,
    )
    if nfr_terms and not re.search(
        r"\b(?:p\d{2}|percentile|ms|millisecond|second|seconds|giây|"
        r"minute|minutes|phút|%|rto|rpo|slo|sla)\b",
        lowered,
    ):
        findings.append(
            "WARN: Quality/NFR language found without an explicit measurable threshold."
        )

    return findings


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Review Markdown BA specifications for common completeness risks."
    )
    parser.add_argument("files", nargs="+", type=Path)
    args = parser.parse_args()

    exit_code = 0
    for path in args.files:
        print(f"{path}:")
        if not path.is_file():
            print("  ERROR: File does not exist.")
            exit_code = 2
            continue
        try:
            findings = lint(path)
        except UnicodeDecodeError:
            print("  ERROR: File is not valid UTF-8 Markdown/text.")
            exit_code = 2
            continue
        if findings:
            for finding in findings:
                print(f"  {finding}")
            if any(item.startswith("ERROR:") for item in findings):
                exit_code = max(exit_code, 2)
            else:
                exit_code = max(exit_code, 1)
        else:
            print("  OK: No common structural risks found.")

    return exit_code


if __name__ == "__main__":
    sys.exit(main())
