"""One Line to Your Boss You'd Never Send.

Writes a single line of at most 200 characters to ``entry.txt`` in the
output directory named by ``MAKEFUN_OUTPUT_DIR``, falling back to
``/output`` as the bounty rules require. The path never depends on the
working directory and nothing is written into the repository, so the
program runs the same from anywhere, including a read-only repo mount.
"""

from __future__ import annotations

import os
import unicodedata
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

    # Invisible characters could smuggle a second message past a human
    # reviewer while changing what a judge's renderer shows, so reject
    # every control/format character (zero-width joiners, bidi overrides,
    # soft hyphens) and any combining mark that would alter a glyph.
    for ch in text:
        category = unicodedata.category(ch)
        if category.startswith("C") or category in ("Mn", "Me"):
            raise ValueError(f"line contains an invisible character: U+{ord(ch):04X}")
    # Placeholder debris from drafting must never reach the gate.
    for debris in ("todo", "lorem", "placeholder", "[", "]", "{", "}", "<", ">", "_", "*"):
        if debris in lowered:
            raise ValueError(f"line contains drafting debris: {debris!r}")
    # Deadpan delivery: the line is funnier flat. A shouted or pleading
    # version (exclamation, question, all-caps word) breaks the tone the
    # brief promises, so pin it down.
    if "!" in text or "?" in text:
        raise ValueError("line must stay deadpan: no exclamation or question marks")
    for word in words:
        letters = [ch for ch in word if ch.isalpha()]
        if len(letters) > 1 and all(ch.isupper() for ch in letters):
            raise ValueError(f"line must not shout: {word!r}")
    if not text[0].isupper():
        raise ValueError("line must open like a finished sentence")
    # Exactly one em dash, spaced on both sides: it is the hinge between
    # the boss's two letters and the employee's year of dread. A second
    # dash would split the one breath the joke is told in.
    if text.count("—") != 1 or " — " not in text:
        raise ValueError("line needs exactly one spaced em dash as its hinge")
    if "-" in text.replace("three-page", ""):
        raise ValueError("line must not mix hyphen styles outside 'three-page'")
    # The quoted reply is the only quoted speech; unbalanced or extra
    # quotes would blur who said the devastating two letters.
    if text.count("'") != 2:
        raise ValueError("line must quote exactly one reply")
    # Five commas carry the escalation (report, wait, vanishing, firing
    # rehearsal, resignation); losing or gaining one changes the timing.
    if text.count(",") != 5:
        raise ValueError("line must keep its five escalation commas")
    # "22" is the only number: a second figure would compete with the
    # wait that makes the reply absurd.
    digits = "".join(ch for ch in text if ch.isdigit())
    if digits != "22":
        raise ValueError(f"line's only number must be the 22-minute wait, got {digits!r}")
    # Chronology is the joke: report sent, dots bounce, dots vanish,
    # reply lands, then the spiral. Enforce that order so a reordered
    # edit cannot quietly break cause and effect.
    beats = (
        "three-page report",
        "your typing dots",
        "vanished twice",
        "'ok.'",
        "rehearsed being fired",
        "drafted a resignation",
        "aged a year for punctuation",
    )
    positions = [lowered.index(beat) for beat in beats]
    if positions != sorted(positions) or len(set(positions)) != len(positions):
        raise ValueError("line's beats fell out of chronological order")
    # One boss, one employee: second person appears once, first person
    # owns the spiral once. Duplicates would muddy who is being addressed.
    if lowered.count("your ") != 1 or words.count("I") != 1:
        raise ValueError("line must address one boss from one employee")
    # A repeated adjacent word is the classic copy-edit slip in a line
    # this short; catch it mechanically.
    normalised = [word.strip(".,;:!?\"'()—").lower() for word in words]
    for first, second in zip(normalised, normalised[1:]):
        if first and first == second:
            raise ValueError(f"line repeats a word back to back: {first!r}")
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
