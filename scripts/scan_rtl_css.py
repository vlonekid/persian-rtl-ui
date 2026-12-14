#!/usr/bin/env python3
"""
Static RTL audit for CSS files.

Finds physical direction properties (left/right/margin-left/padding-left/...)
and suggests logical equivalents. Exit code 1 when findings exceed --max.

Usage:
    python scan_rtl_css.py --path ./assets/css
    python scan_rtl_css.py --path ./style.css --json-out rtl-report.json
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

RULES = [
    (re.compile(r"(?<![-\w])margin-left\s*:"), "margin-inline-start"),
    (re.compile(r"(?<![-\w])margin-right\s*:"), "margin-inline-end"),
    (re.compile(r"(?<![-\w])padding-left\s*:"), "padding-inline-start"),
    (re.compile(r"(?<![-\w])padding-right\s*:"), "padding-inline-end"),
    (re.compile(r"(?<![-\w])border-left(-color|-style|-width)?\s*:"), "border-inline-start$1"),
    (re.compile(r"(?<![-\w])border-right(-color|-style|-width)?\s*:"), "border-inline-end$1"),
    (re.compile(r"(?<![-\w])text-align\s*:\s*(left|right)\b"), "text-align: start/end"),
    (re.compile(r"(?<![-\w])float\s*:\s*(left|right)\b"), "float: inline-start/inline-end"),
    (re.compile(r"(?<![-\w])clear\s*:\s*(left|right)\b"), "clear: inline-start/inline-end"),
    (re.compile(r"(?<![-\w])(left|right)\s*:\s*[^;{}]+;"), "inset-inline-start/end"),
    (re.compile(r"background-position\s*:\s*(left|right)\b"), "background-position: inline-start/end"),
    (re.compile(r"[^-]border-(top|bottom)-(left|right)-radius\s*:"), "border-start-start-radius / logical corner"),
]

COMMENT_PATTERN = re.compile(r"/\*.*?\*/", re.S)
LINE_COMMENT = re.compile(r"(?<!:)//[^\n]*")
IGNORE_LINE = re.compile(r"rtl-audit-ignore|logical-ok", re.I)


def iter_files(path: Path) -> list[Path]:
    if path.is_file():
        return [path]
    return sorted(p for p in path.rglob("*.css") if p.is_file())


def scan_file(path: Path) -> list[dict]:
    text = path.read_text(encoding="utf-8-sig", errors="replace")
    cleaned = COMMENT_PATTERN.sub(lambda m: "\n" * m.group(0).count("\n"), text)
    findings: list[dict] = []
    for lineno, line in enumerate(cleaned.splitlines(), start=1):
        if IGNORE_LINE.search(line):
            continue
        for pattern, suggestion in RULES:
            for match in pattern.finditer(line):
                findings.append({
                    "file": str(path),
                    "line": lineno,
                    "text": line.strip()[:160],
                    "match": match.group(0).strip(),
                    "suggest": suggestion,
                })
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Find physical RTL-unsafe CSS properties")
    parser.add_argument("--path", required=True, help="CSS file or directory")
    parser.add_argument("--max", type=int, default=-1, help="Fail if findings exceed this count (default: never fail)")
    parser.add_argument("--json-out", help="Write JSON report")
    args = parser.parse_args()

    path = Path(args.path)
    if not path.exists():
        print(f"Path not found: {path}", file=sys.stderr)
        return 2

    files = iter_files(path)
    all_findings: list[dict] = []
    for file in files:
        all_findings.extend(scan_file(file))

    for f in all_findings:
        print(f"{f['file']}:{f['line']}  {f['match']}  ->  {f['suggest']}")
        print(f"    {f['text']}")

    print(f"\nScanned {len(files)} file(s); {len(all_findings)} physical direction propert{'y' if len(all_findings) == 1 else 'ies'} found.")

    if args.json_out:
        out = Path(args.json_out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps({"files": len(files), "findings": all_findings}, ensure_ascii=False, indent=2), encoding="utf-8")

    if args.max >= 0 and len(all_findings) > args.max:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
