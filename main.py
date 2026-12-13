"""One Line to Your Boss You'd Never Send.

Writes a single line of at most 200 characters to ``entry.txt`` in the
output directory named by ``MAKEFUN_OUTPUT_DIR``, falling back to
``/output`` as the bounty rules require. The path never depends on the
working directory and nothing is written into the repository, so the
program runs the same from anywhere, including a read-only repo mount.
"""

from __future__ import annotations

import os
from pathlib import Path

# The field is saturated with Friday "quick questions", stolen all-hands
# ideas and renamed final_v7 files, so this line picks a smaller, fresher
# moment every employee knows: the typing indicator. Three pages of work
# go in, the dots bounce for 22 minutes and vanish twice, and all that
# comes back is "ok." — the dread in that gap is the joke, and the
# punctuation is the punchline.
LINE = (
    "After my three-page report, your typing dots bounced for 22 minutes, "
    "vanished twice, then delivered 'ok.' — I rehearsed being fired, "
    "drafted a resignation, and aged a year for punctuation."
)

LIMIT = 200


def check_line(text: str) -> str:
    """Validate the line against the gate and this entry's own promises.

    The sealed gate wants UTF-8 text of 1 to 200 characters that is not
    only white space. On top of that, the brief wants exactly one line
    spoken to a boss about one exact moment, so the checks below pin the
    details the joke stands on: the report, the dots, the wait, and the
    two-letter reply. A careless edit should fail here, loudly, instead
    of quietly shipping an invalid or off-brief entry.
    """
    if not isinstance(text, str):
        raise TypeError("line must be a string")
    if not text.strip():
        raise ValueError("line must not be empty or whitespace-only")
    if text != text.strip():
        raise ValueError("line must not carry leading or trailing space")
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(f"line is {len(text)} characters, limit is {LIMIT}")
    for ch in text:
        if ch in "\n\r\t\v\f\0":
            raise ValueError("line must be a single line, no control characters")
        if ch != " " and ch.isspace():
            raise ValueError("line must use plain spaces only")
    if "  " in text:
        raise ValueError("line must not contain double spaces")
    # The em dash is deliberate; the line must survive a strict UTF-8
    # round trip unchanged rather than degrade into replacement glyphs.
    if text.encode("utf-8", "strict").decode("utf-8", "strict") != text:
        raise ValueError("line is not clean UTF-8 text")
    if "\ufffd" in text:
        raise ValueError("line must not contain replacement characters")

    lowered = text.lower()
    # Second person throughout: this is said to the boss, not about one.
    for anchor in (
        "your typing dots",
        "three-page report",
        "22 minutes",
        "vanished twice",
        "'ok.'",
        "rehearsed being fired",
        "drafted a resignation",
    ):
        if anchor not in lowered:
            raise ValueError(f"line lost a load-bearing detail: {anchor!r}")
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        raise ValueError("line must not contain a link")
    if not text.endswith("."):
        raise ValueError("line should land as one finished spoken sentence")
    # 'ok.' carries its own full stop inside the quote; the only other
    # one is the closing stop. More than that means a second sentence
    # has crept into a one-line entry.
    if text.count(".") != 2:
        raise ValueError("line must stay one sentence plus the quoted 'ok.'")
    if ".." in text or "!!" in text or "??" in text:
        raise ValueError("line must not use doubled punctuation")
    words = text.split(" ")
    if not 15 <= len(words) <= 40:
        raise ValueError(f"line is {len(words)} words, outside the spoken range")
    for word in words:
        if word != "—" and not word.strip(".,;:!?\"'()"):
            raise ValueError(f"punctuation-only word in line: {word!r}")
    return text


def destination() -> Path:
    """Where ``entry.txt`` belongs, independent of the working directory."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    folder = Path(configured) if configured else Path("/output")
    return folder / "entry.txt"


def main() -> None:
    line = check_line(LINE)
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file is exactly the one reviewed line.
    target.write_text(line, encoding="utf-8")
    # The grader may read as another user; do not inherit a tight umask.
    os.chmod(target, 0o644)
    if target.read_bytes() != line.encode("utf-8"):
        raise OSError("written entry does not match the validated line")


if __name__ == "__main__":
    main()
