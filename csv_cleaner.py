#!/usr/bin/env python3
"""Clean messy CSV files.

Project #29 - Manzi's 100 GitHub Projects Roadmap
"""
from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path


def normalize_header(row: list[str]) -> list[str]:
    """Turn header cells into lower_snake_case names."""
    cleaned = []
    for cell in row:
        name = cell.strip().lower()
        for char in ("-", " ", "/", "."):
            name = name.replace(char, "_")
        while "__" in name:
            name = name.replace("__", "_")
        cleaned.append(name.strip("_"))
    return cleaned


def clean_rows(
    rows: list[list[str]],
    trim: bool = True,
    drop_empty: bool = True,
    dedupe: bool = True,
) -> list[list[str]]:
    """Apply trimming, blank-row removal and deduplication."""
    cleaned: list[list[str]] = []
    seen: set[tuple[str, ...]] = set()

    for row in rows:
        if trim:
            row = [cell.strip() for cell in row]
        if drop_empty and all(cell == "" for cell in row):
            continue
        key = tuple(row)
        if dedupe and key in seen:
            continue
        seen.add(key)
        cleaned.append(row)

    return cleaned


def drop_columns(rows: list[list[str]], columns: list[int]) -> list[list[str]]:
    """Remove 1-based column indexes from every row."""
    remove = {index - 1 for index in columns}
    return [[cell for index, cell in enumerate(row) if index not in remove] for row in rows]


def read_csv(path: str | Path) -> list[list[str]]:
    with open(path, newline="", encoding="utf-8-sig") as handle:
        return list(csv.reader(handle))


def write_csv(path: str | Path, rows: list[list[str]]) -> None:
    with open(path, "w", newline="", encoding="utf-8") as handle:
        csv.writer(handle).writerows(rows)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Clean a CSV file.")
    parser.add_argument("input", help="Input CSV file")
    parser.add_argument("-o", "--output", help="Output CSV file (default: stdout)")
    parser.add_argument("--headers", action="store_true", help="Normalize header names")
    parser.add_argument("--drop-columns", help="Comma-separated 1-based column numbers")
    parser.add_argument("--keep-duplicates", action="store_true", help="Keep duplicate rows")
    parser.add_argument("--keep-empty", action="store_true", help="Keep blank rows")
    parser.add_argument("--no-trim", action="store_true", help="Do not trim cell whitespace")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    rows = read_csv(args.input)
    before = len(rows)

    if args.headers and rows:
        rows[0] = normalize_header(rows[0])

    rows = clean_rows(
        rows,
        trim=not args.no_trim,
        drop_empty=not args.keep_empty,
        dedupe=not args.keep_duplicates,
    )

    if args.drop_columns:
        try:
            columns = [int(value) for value in args.drop_columns.split(",") if value.strip()]
        except ValueError:
            print("--drop-columns expects numbers, e.g. 2,4", file=sys.stderr)
            return 2
        rows = drop_columns(rows, columns)

    if args.output:
        write_csv(args.output, rows)
        print(f"Cleaned {before} row(s) into {len(rows)} row(s): {args.output}")
    else:
        writer = csv.writer(sys.stdout)
        writer.writerows(rows)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())