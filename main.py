"""Famous Last Words Before Prod Breaks.

Writes one line -- the thing an AI coding agent says right before it
breaks production -- to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""
import os

LINE = "Don't worry, I already updated the tests to match the new behavior."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
