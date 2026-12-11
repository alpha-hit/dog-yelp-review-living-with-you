#!/usr/bin/env python3
"""One-line Yelp review, written by the dog who lives here.

The review is built from true measurements of this very file: its line
count, its comment count and its open chore count. The numbers in the
review are therefore verifiable against the repository itself.
"""

from __future__ import annotations

import os
from pathlib import Path


def tally_source(path: Path) -> dict[str, int]:
    """Measure a source file: total lines, comments, open chores.

    Open chores are TODO markers written in comment lines only, so the
    counting code's own string literal is not mistaken for a chore.
    """
    rows = path.read_text(encoding="utf-8").splitlines()
    comment_rows = [row for row in rows if row.strip().startswith("#")]
    return {
        "lines": len(rows),
        "comments": len(comment_rows),
        "todos": sum(row.count("TODO") for row in comment_rows),
    }


def chore_word(count: int) -> str:
    """Singular or plural for the open-chore count."""
    return "chore" if count == 1 else "chores"


def compose_review(stats: dict[str, int]) -> str:
    """Assemble the dog's one-line review from the file's own stats."""
    line = (
        f"Four stars for my landlord, who charges exactly zero rent but "
        f"collects it daily in belly rubs, keeps the heating on, and "
        f"somehow wrote a {stats['lines']}-line house rulebook with "
        f"{stats['comments']} footnotes and {stats['todos']} unfinished "
        f"{chore_word(stats['todos'])}, but I docked one star because he "
        f"still calls the vacuum 'the monster' and hides behind the "
        f"sofa with me."
    )
    if "\n" in line or not 30 <= len(line.split()) <= 60:
        raise SystemExit("review must be exactly one line of 30-60 words")
    return line


def deliver_review(line: str) -> Path:
    """Write the review to entry.txt and verify it read back identical."""
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or str(Path(__file__).resolve().parent)
    target = Path(target_dir) / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    if target.read_text(encoding="utf-8") != line + "\n":
        raise SystemExit("entry.txt did not read back byte-identical to the review")
    return target


# TODO: teach the human to share the last bite of toast.
def main() -> None:
    stats = tally_source(Path(__file__).resolve())
    line = compose_review(stats)
    target = deliver_review(line)
    print(line)
    print(f"[wrote {target}]")


if __name__ == "__main__":
    main()
