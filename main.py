#!/usr/bin/env python3
"""Bitcoin closing-price prediction for 6 December 2026.

One fixed, deterministic forecast: a single closing price in USD
plus a short reason. No randomness, no network calls, no input
needed — the program prints the prediction and exits.
"""

import os
import sys

PRICE = 54250
DATE = "2026-12-06"
REASON = ("After an 11% crash to a two-year low on crypto-security "
          "fears, buyers defend the $50,000 level and BTC steadies "
          "into a modest relief bounce by the weekend.")


def format_prediction():
    """Render the forecast as one short text block."""
    lines = [
        "Bitcoin (BTC) predicted close for %s: $%s" % (DATE, f"{PRICE:,}"),
        "",
        REASON,
    ]
    return "\n".join(lines) + "\n"


def write_output(text):
    """Best-effort copy of the prediction to the output directory.

    Never raises: on a read-only filesystem the printed stdout
    above is already the entry, so a failed write is harmless.
    """
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(outdir, exist_ok=True)
        with open(os.path.join(outdir, "entry.txt"),
                  "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        pass


def main():
    """Print first, write best-effort, always exit 0."""
    text = format_prediction()
    print(text, end="", flush=True)
    write_output(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
