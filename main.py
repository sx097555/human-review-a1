"""One-line review of being human."""

import os

LINE = "Excellent sunsets and snacks, but the free trial ends and you must work weekdays until death. ★★★☆☆"


def main() -> None:
    words = LINE.split()
    assert len(words) <= 25, f"too many words: {len(words)}"
    assert len(LINE) <= 180, f"too many chars: {len(LINE)}"
    # Single sentence-ish: one sentence terminator before the star rating.
    assert LINE.count(".") == 1 and LINE.rstrip("★☆ ").endswith(".")
    assert LINE[-5:].strip("★☆") == "", "must close with a star rating"

    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        out = "./entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")

    print(LINE)
    print(f"words={len(words)} chars={len(LINE)} -> {out}")


if __name__ == "__main__":
    main()
