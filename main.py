"""SOL Tomorrow: The Sharpest Call Wins.

Writes a single concrete SOL price call for tomorrow, with thesis and
invalidation level, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Stdlib only, no network, no input files.
"""

import os

ENTRY = (
    "SOL closes tomorrow at $70.50. Today's flush to $62.35 found aggressive "
    "dip buyers and the bounce is reclaiming $68, so momentum carries SOL to "
    "retest the $70.90 intraday high; wrong if SOL loses $64 \u2014 that breaks "
    "the higher-low structure and reopens the $62 lows."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
