# CSV Cleaner

> Project #29 - [Manzi's 100 GitHub Projects Roadmap](https://github.com/Manzi-ol)

A dependency-free Python CLI for the boring part of data work: trimming
whitespace, dropping blank rows, removing duplicates and normalizing headers.

## Features

- Trim every cell
- Drop rows that are completely empty
- Remove duplicate rows while keeping the first
- Normalize headers (`First Name` -> `first_name`)
- Drop specific columns by number
- Reads and writes UTF-8 CSVs, including files with a BOM (Excel exports)
- Reports how many rows were changed

## Use it

```bash
python csv_cleaner.py dirty.csv -o clean.csv
python csv_cleaner.py dirty.csv -o clean.csv --headers
python csv_cleaner.py dirty.csv -o clean.csv --drop-columns 2,4
python csv_cleaner.py dirty.csv --keep-duplicates --keep-empty -o clean.csv
```

| Flag | Meaning |
|------|---------|
| `-o, --output` | Output file (default: stdout) |
| `--headers` | Normalize header names |
| `--drop-columns` | Comma-separated 1-based column numbers to remove |
| `--keep-duplicates` | Do not deduplicate rows |
| `--keep-empty` | Keep blank rows |
| `--no-trim` | Keep cell whitespace |

## Example

Input:

```
 First Name , Last Name , City
Manzi, Dior , Kigali
Manzi, Dior , Kigali

Grace , , Kigali
```

```bash
python csv_cleaner.py dirty.csv --headers -o clean.csv
```

Output:

```
first_name,last_name,city
Manzi,Dior,Kigali
Grace,,Kigali
```

## Test

```bash
python -m unittest -v
```

## Layout

| File | Purpose |
|------|---------|
| `csv_cleaner.py` | Cleaning functions and CLI |
| `test_csv_cleaner.py` | Tests |

---

Built by [Manzi](https://github.com/Manzi-ol) - Phase 2: Real Projects.

## Install

```bash
pip install manzi-csv-cleaner
csv-cleaner --help
```

Prebuilt wheels and sdists are attached to every GitHub Release. `publish.yml` ships the package to PyPI via Trusted Publishing (no API token).
