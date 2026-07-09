#!/usr/bin/env python3
"""
Deduplicate a plain txt file of addresses (one per line), preserving order.
Prompts for the file path so you can run it repeatedly without editing the script.

Usage:
    python dedupe_addresses.py
    (then paste the txt path when asked)
"""

import sys
from pathlib import Path

def main():
    in_path_str = input("Enter path to the txt file: ").strip().strip('"').strip("'")
    in_path = Path(in_path_str)

    if not in_path.exists():
        print(f"File not found: {in_path}")
        sys.exit(1)

    out_dir = Path(r"C:\Users\Jo$h\Desktop\Visual Studio Code\Sol-Recovery\deduplicated")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{in_path.stem}_unique.txt"

    with open(in_path, encoding="utf-8") as f:
        addrs = [line.strip() for line in f if line.strip()]

    seen = set()
    unique = []
    for a in addrs:
        if a not in seen:
            seen.add(a)
            unique.append(a)

    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(unique))

    print(f"{len(addrs)} total -> {len(unique)} unique -> {out_path}")

if __name__ == "__main__":
    main()