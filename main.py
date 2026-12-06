#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — one-line forecast.

Writes a single line (at most 140 characters) forecasting how chaotic
the 2027 economic crisis will be to /output/entry.txt.

Pure Python standard library only — no third-party imports, no network.
The line is one concrete scene, one specific number, and one thing a
person would say out loud when it happens, locked into a single arc:
the chalked prices double in ten weeks, the paycheck halves with
them, and the baker congratulates you for affording less — the
numbers interlock: $6.40 to $12.50 is a loaf becoming half a loaf.
"""

import os

ENTRY = "The bakery chalked $6.40 in January and $12.50 in March, and the baker smiles, 'Congratulations - your paycheck buys half a loaf now.'"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    if not 1 <= len(text) <= 140:
        raise SystemExit("entry must be 1-140 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
