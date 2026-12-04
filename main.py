"""SOL Tomorrow v2 entry writer (batch 244).

Writes a single sharp Solana price call for tomorrow (Sunday 6 Dec 2026)
to entry.txt. Pure standard library, deterministic, no network access.
"""

import os

ENTRY_TEXT = (
    "SOL closes Sunday at $60-$62: after failing twice to reclaim the "
    "$69.05 Sunday low, it slides with Bitcoin under $52,000 while ETF "
    "buyers wait for the Fed's Dec 9 decision. Wrong on a daily close "
    "above $69.05, which reopens $71.30, the falling 20-day average."
)


def main():
    text = ENTRY_TEXT
    stripped = text.strip()
    if not stripped:
        raise SystemExit("refusing to write a blank entry")
    if not 1 <= len(text) <= 300:
        raise SystemExit(
            "refusing to write entry of %d chars (sealed gate is 1-300)"
            % len(text)
        )
    if text.count(".") < 1:
        raise SystemExit("refusing to write entry with no sentence close")
    out_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print("wrote %s (%d chars)" % (path, len(text)))


if __name__ == "__main__":
    main()
