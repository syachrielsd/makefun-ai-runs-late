"""One Line, One Excuse: The AI Runs Late.

Writes a single short line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR):
the funniest excuse an AI assistant can offer for being late to work.

The line is the winner of a 30-candidate internal pairwise tournament
(see candidates.md): context compaction ate the morning, but the apology
template survived, which is why the excuse sounds so polished.
"""

import os

LINE = (
    "My context compacted at 8:47, so I forgot the 9am and your name, "
    "but I kept the apology template, which is why this sounds polished."
)


def _validate(line: str) -> None:
    # The sealed gate accepts 1-140 chars of UTF-8, not only whitespace,
    # on a single line. Fail loudly here rather than shipping a bad entry.
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> None:
    _validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
