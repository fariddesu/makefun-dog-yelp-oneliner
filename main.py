"""Program that writes the dog's one-line Yelp review for the make.fun bounty."""

import argparse
import os
import sys
from pathlib import Path

MAX_LINE_LENGTH = 199
REVIEW_LINE = (
    "Four stars: the couch is perfect and food falls off the table every night, "
    "but the human keeps washing my favourite slipper."
)


def validate_review(text: str) -> str:
    """Validate that the review meets the single-line, UTF-8, 1..199 char gate."""
    if not text.strip():
        raise ValueError("Review cannot be empty or whitespace only.")
    if "\n" in text or "\r" in text:
        raise ValueError("Review must be a single line with no line breaks.")
    if len(text) > MAX_LINE_LENGTH:
        raise ValueError(
            f"Review exceeds {MAX_LINE_LENGTH} characters (got {len(text)})."
        )
    text.encode("utf-8")
    return text


def get_output_file(explicit_path: str | None = None) -> Path | None:
    """Resolve where to write entry.txt when running in the grading sandbox."""
    if explicit_path:
        return Path(explicit_path)
    env_path = os.environ.get("MAKEFUN_OUTPUT")
    if env_path:
        return Path(env_path)
    sandbox_dir = Path("/output")
    if os.name != "nt" or sandbox_dir.is_dir():
        return sandbox_dir / "entry.txt"
    return None


def write_review(target: Path, text: str) -> None:
    """Write the review as exact UTF-8 bytes with no trailing newline."""
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Write and print the dog's one-line Yelp review."
    )
    parser.add_argument(
        "--output",
        help="Optional output file path (defaults to /output/entry.txt in Linux sandbox).",
    )
    args = parser.parse_args(argv)

    review = validate_review(REVIEW_LINE)
    target = get_output_file(args.output)
    if target is not None:
        write_review(target, review)
    sys.stdout.write(f"{review}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
