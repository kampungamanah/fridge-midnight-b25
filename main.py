#!/usr/bin/env python3
"""Entry generator for the 'Fridge at Midnight' one-line bounty.

The program holds a single candidate sentence, puts it through a
small scorecard of structural checks, and only then writes it to
/output/entry.txt.  After writing, the file is read back as raw
bytes and compared against the expected UTF-8 encoding, so a
truncated or mangled write can never slip through silently.
"""

import re
import sys
from pathlib import Path

CANDIDATE = (
    "At 12:18 I told the fridge I only wanted water, ate nine pickles "
    "and half a cheesecake barefoot, then thanked my only confidant\u2014who "
    "watched me wash one fork three times to hide the evidence, which "
    "technically makes us accomplices."
)

DESTINATION = Path("/output/entry.txt")
CHAR_BUDGET = 280

QUANTITY_WORDS = {
    "one", "two", "three", "four", "five", "six",
    "seven", "eight", "nine", "ten", "eleven", "twelve", "half",
}
REQUIRED_SCENE_WORDS = ("fridge", "confidant", "watched")
REQUIRED_MENU_WORDS = ("water", "pickle", "cheesecake")
CLOSING_TURN = "accomplices"


def _sentence_endings(text: str) -> int:
    """Count terminal punctuation, ignoring the colon inside a time."""
    stripped = re.sub(r"\d{1,2}:\d{2}", "TIME", text)
    return len(re.findall(r"[.!?]+(?=\s|$)", stripped))


def _quantities_present(text: str) -> list:
    words = re.findall(r"[a-z]+", text.lower())
    return [w for w in words if w in QUANTITY_WORDS]


def scorecard(text: str) -> dict:
    """Return a dict of named pass/fail checks for the candidate."""
    lowered = text.lower()
    checks = {}
    checks["non_empty"] = bool(text.strip())
    checks["single_line"] = "\n" not in text and "\r" not in text
    checks["within_budget"] = 1 <= len(text) <= CHAR_BUDGET
    try:
        text.encode("utf-8")
        checks["utf8_encodable"] = True
    except UnicodeEncodeError:
        checks["utf8_encodable"] = False
    checks["exactly_one_sentence"] = (
        _sentence_endings(text) == 1 and text.rstrip().endswith(".")
    )
    checks["has_clock_time"] = bool(re.search(r"\b\d{1,2}:\d{2}\b", text))
    checks["three_or_more_counted_details"] = len(_quantities_present(text)) >= 3
    checks["scene_words_present"] = all(w in lowered for w in REQUIRED_SCENE_WORDS)
    checks["menu_words_present"] = all(w in lowered for w in REQUIRED_MENU_WORDS)
    checks["closing_turn_present"] = CLOSING_TURN in lowered
    return checks


def report(checks: dict, text: str) -> None:
    for name, ok in checks.items():
        print(f"  {'PASS' if ok else 'FAIL'}  {name}")
    clock = re.search(r"\b\d{1,2}:\d{2}\b", text)
    print(f"  clock time: {clock.group(0) if clock else 'none'}")
    print(f"  counted details: {', '.join(_quantities_present(text))}")
    print(f"  characters: {len(text)} / {CHAR_BUDGET}")
    print(f"  utf-8 bytes: {len(text.encode('utf-8'))}")


def emit(text: str, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(text.encode("utf-8"))


def verify_roundtrip(text: str, destination: Path) -> None:
    raw = destination.read_bytes()
    expected = text.encode("utf-8")
    if raw != expected:
        raise RuntimeError(
            f"round-trip mismatch: file holds {len(raw)} bytes, "
            f"expected {len(expected)} bytes"
        )
    decoded = raw.decode("utf-8")
    if decoded != text:
        raise RuntimeError("decoded file content differs from candidate")


def run(argv: list) -> int:
    checks = scorecard(CANDIDATE)
    failures = [name for name, ok in checks.items() if not ok]
    print("scorecard for the midnight-fridge entry:")
    report(checks, CANDIDATE)
    if failures:
        print(f"aborting: failed checks -> {', '.join(failures)}", file=sys.stderr)
        return 1
    if "--check-only" in argv:
        print("check-only mode: nothing written")
        return 0
    emit(CANDIDATE, DESTINATION)
    verify_roundtrip(CANDIDATE, DESTINATION)
    print(f"wrote {DESTINATION} and verified the bytes on disk")
    print(CANDIDATE)
    return 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
