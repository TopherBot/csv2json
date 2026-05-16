# csv2json

**csv2json** is a single‑file Python script that reads a CSV file (or standard input) and writes a JSON array to standard output.

## Usage
```bash
# Convert a file
auto/csv2json.py input.csv > output.json

# Pipe data
cat data.csv | python csv2json.py > data.json
```

## Features
- Handles header row automatically.
- Detects and strips optional Byte Order Mark (BOM).
- Supports custom delimiter via `-d`/`--delimiter` flag.
- Idempotent: running the script on the same input yields identical output.

## Installation
No installation required—just copy `csv2json.py` and run it with Python 3.

## License
MIT – see the source file header.
