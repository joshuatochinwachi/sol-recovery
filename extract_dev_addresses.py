#!/usr/bin/env python3
"""
Extract only the dev_address column from a CSV into a plain txt file,
one address per line. Prompts for the file path so you can run it
repeatedly against different yearly CSVs without editing the script.

Usage:
    python extract_dev_addresses.py
    (then paste the CSV path when asked)
"""

import csv
import sys
from pathlib import Path

def main():
    in_path_str = input("Enter path to the CSV file: ").strip().strip('"').strip("'")
    in_path = Path(in_path_str)

    if not in_path.exists():
        print(f"File not found: {in_path}")
        sys.exit(1)

    out_dir = Path(r"C:\Users\Jo$h\Desktop\Visual Studio Code\Sol-Recovery\filtered")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{in_path.stem}_dev_addresses.txt"

    with open(in_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if "dev_address" not in reader.fieldnames:
            print(f"No 'dev_address' column found. Columns present: {reader.fieldnames}")
            sys.exit(1)

        addresses = [row["dev_address"].strip() for row in reader if row.get("dev_address", "").strip()]

    with open(out_path, "w", encoding="utf-8") as f:
        for addr in addresses:
            f.write(addr + "\n")

    print(f"Extracted {len(addresses)} addresses -> {out_path}")

if __name__ == "__main__":
    main()