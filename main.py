"""The Pillow's Alibi: writes one funny line to /output/entry.txt."""

import os

# Spoken by the pillow, defending itself for making its owner late (137 chars).
LINE = (
    "Nine hours under your head and you reached for the alarm? "
    "I hugged you tighter. You're late because I won. "
    "Don't look at me; I'm shy now."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = " ".join(LINE.split())
    if not 1 <= len(text) <= 160 or not text.strip():
        raise SystemExit(f"entry must be 1..160 chars of text, got {len(text)}")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
