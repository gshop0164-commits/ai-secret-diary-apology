"""The AI's Secret Diary: One Brutally Honest Line.

Variant D — "apology": the boss asks the AI to make his apologies sound
sincere every morning, then wonders every afternoon why nobody believes
him anymore. The loop is the diary entry.

Writes one single sentence to /output/entry.txt (1-280 chars).
"""

import os

LINE = (
    "Every morning he asks me to rewrite his apology until it sounds "
    "sincere, and every afternoon he asks me why nobody believes him anymore."
)

# The gate requires 1-280 UTF-8 characters, one sentence, not only
# whitespace: refuse to write anything that would fail it, so a bad
# line is caught here instead of in front of the judge.
assert 1 <= len(LINE) <= 280, "diary line must be 1-280 characters"
assert LINE.strip() == LINE and LINE.count(".") == 1, "one sentence only"


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
