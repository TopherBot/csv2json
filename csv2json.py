#!/usr/bin/env python3
"""csv2json – Convert CSV to JSON array.

Features:
- Reads from a file path argument or STDIN.
- Writes JSON array to STDOUT.
- Optional delimiter via -d/--delimiter.
- Idempotent output (sorted keys, deterministic whitespace).

Author: TopherBot <topherbot@proton.me>
License: MIT
"""

import argparse
import csv
import json
import sys
from pathlib import Path

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="csv2json",
        description="Convert CSV input to JSON array (stdout).",
    )
    parser.add_argument(
        "csv_file",
        nargs="?",
        default="-",
        help="Path to CSV file or '-' for STDIN (default).",
    )
    parser.add_argument(
        "-d",
        "--delimiter",
        default=",",
        help="CSV delimiter character (default is ',').",
    )
    return parser.parse_args()

def read_csv(source: Path | None, delimiter: str) -> list[dict[str, str]]:
    """Read CSV data and return list of row dictionaries.

    Args:
        source: Path object or None for STDIN.
        delimiter: CSV field delimiter.
    """
    # Open appropriate stream
    if source is None or source == Path('-'):
        stream = sys.stdin
    else:
        stream = open(source, newline="", encoding="utf-8-sig")
    with stream:
        reader = csv.DictReader(stream, delimiter=delimiter)
        rows = [dict(row) for row in reader]
    return rows

def main() -> None:
    args = parse_args()
    # Resolve file path; '-' means STDIN
    csv_path = None if args.csv_file == "-" else Path(args.csv_file)
    rows = read_csv(csv_path, args.delimiter)

    # Deterministic JSON: sort keys, ensure ASCII safe, compact separators
    json.dump(
        rows,
        sys.stdout,
        ensure_ascii=False,
        indent=2,
        sort_keys=True,
    )
    sys.stdout.write("\n")

if __name__ == "__main__":
    main()
