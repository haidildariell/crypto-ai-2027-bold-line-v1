"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold one-line prediction (crypto + AI, 2027) to
/output/entry.txt. Stdlib only, deterministic, no network.
"""

import os

PREDICTION = (
    "In 2027, the largest holder of at least one top-20 token by market "
    "cap will be an autonomous AI trading system, verifiable onchain, "
    "humans excluded from the wallet's control."
)


def write_entry(line, output_dir):
    """Write a single prediction line to entry.txt in output_dir."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    return path


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    write_entry(PREDICTION, output_dir)


if __name__ == "__main__":
    main()
