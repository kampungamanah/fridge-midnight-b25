"""One Line: The Fridge at Midnight — make.fun entry program.

Writes a single sentence (at most 280 characters) to /output/entry.txt.
The line casts the fridge as the witness and confidant of a midnight
snacking ritual: a stated errand (water), counted foods (nine pickles,
half a cheesecake), one evidence-hiding ritual (a fork washed three
times), and a final turn that makes the fridge an accomplice rather
than a judge. Eight drafts were written and scored against the judge
brief; see DRAFTS.md for the set and why this line won it.
"""

import os
import re
import sys

LINE = (
    "At 12:18 I told the fridge I only wanted water, ate nine pickles "
    "and half a cheesecake barefoot, then thanked my only confidant—who "
    "watched me wash one fork three times to hide the evidence, which "
    "technically makes us accomplices."
)

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"

# Concrete anchors the benchmark asks for: a clock time, counted foods,
# the witness/confidant framing, and the closing twist word.
CLOCK_TIME = re.compile(r"\b\d{1,2}:\d{2}\b")
NUMBER_WORDS = ("one", "two", "three", "four", "five", "six", "seven",
                "eight", "nine", "ten", "eleven", "twelve", "half")
FOOD_WORDS = ("pickle", "cheesecake", "water")
FRAMING_WORDS = ("fridge", "confidant", "watched")
TWIST_WORD = "accomplices"


def sentence_count(text):
    """Count sentence-ending punctuation marks outside the clock time."""
    without_clock = CLOCK_TIME.sub("", text)
    return len(re.findall(r"[.!?]", without_clock))


def check(text):
    """Gate and brief checks; raises AssertionError on any failure."""
    assert text.strip(), "entry is empty or only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} characters, outside 1..{MAX_CHARS}"
    )
    text.encode("utf-8")  # raises if not encodable as UTF-8
    assert sentence_count(text) == 1, "entry must be exactly one sentence"
    assert text.endswith("."), "the single sentence must end with a period"
    assert CLOCK_TIME.search(text), "missing a concrete clock time"
    lowered = text.lower()
    numbers = [w for w in NUMBER_WORDS if re.search(rf"\b{w}\b", lowered)]
    assert len(numbers) >= 3, f"only {len(numbers)} counted specifics"
    for word in FOOD_WORDS:
        assert word in lowered, f"missing food detail: {word}"
    for word in FRAMING_WORDS:
        assert word in lowered, f"missing witness framing: {word}"
    assert TWIST_WORD in lowered, "missing the closing twist"
    return numbers


def audit(text):
    """Print the brief points the line is built against, one per line."""
    numbers = check(text)
    clock = CLOCK_TIME.search(text).group(0)
    foods = [w for w in FOOD_WORDS if w in text.lower()]
    print(f"scene: fridge opened at {clock}, barefoot, in one sentence")
    print(f"counted specifics ({len(numbers)}): {', '.join(numbers)}")
    print(f"named foods ({len(foods)}): {', '.join(foods)}")
    print("framing: the fridge watched, so it is a witness and confidant")
    print(f"twist: the last word before the period is '{TWIST_WORD}'")
    print(f"length: {len(text)} of {MAX_CHARS} characters allowed")
    return numbers


def main():
    if "--audit" in sys.argv[1:]:
        audit(LINE)
        print("audit passed; no file written")
        return 0
    numbers = check(LINE)
    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE, "written file does not match the checked line"
    check(written)
    print(
        f"wrote {OUTPUT_PATH}: {len(written)} characters, "
        f"{len(written.encode('utf-8'))} bytes, "
        f"{len(written.split())} words, "
        f"{sentence_count(written)} sentence, "
        f"counted specifics: {', '.join(numbers)}"
    )
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
