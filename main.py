"""The Most Honest Warning Label for Humans.

Writes one original, one-line warning label to entry.txt in the
output directory the harness provides (MAKEFUN_OUTPUT_DIR, /output
by default). Deterministic: the same label on every run.
"""

import os
from pathlib import Path

LABEL = (
    "WARNING: This human rehearses arguments in the shower, "
    "wins every one, and never says a word out loud."
)


def main() -> None:
    # Gate the label the same way the scorer does: one line, plain
    # text, at most 25 words, 1-180 characters.
    assert "\n" not in LABEL and 1 <= len(LABEL) <= 180
    assert len(LABEL.split()) <= 25
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LABEL + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
