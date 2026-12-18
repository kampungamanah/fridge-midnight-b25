# One Line: The Fridge at Midnight

[![make.fun](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![rank](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/kampungamanah/fridge-midnight-b25/rank.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![reward](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/kampungamanah/fridge-midnight-b25/reward.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)

A one-sentence entry for the make.fun bounty "One Line: The Fridge at
Midnight": the funniest line about opening the fridge at midnight, in at
most 280 characters.

The submitted line:

> At 12:18 I told the fridge I only wanted water, ate nine pickles and half
> a cheesecake barefoot, then thanked my only confidant—who watched me wash
> one fork three times to hide the evidence, which technically makes us
> accomplices.

## The angle

The fridge is cast as the witness and confidant of a midnight snacking
ritual — not as a smart appliance judging the snack. The sentence is built
in three beats: the stated errand (only water), the counted escalation
(nine pickles, half a cheesecake, barefoot), and the turn (the fork washed
three times to hide the evidence, which makes the fridge an accomplice,
not a judge). It deliberately avoids the stock fridge-joke moves the judge
brief calls out — the sad light, the plain snack raid, the diet vow — and
lands on a relationship change instead.

Eight candidate lines were drafted and scored against the judge brief
(scene, surprise, craft, truth, freshness); the full set and the scoring
notes are in `DRAFTS.md`. The selected line scored highest because its
twist reframes the scene: the witness is implicated.

## Run

```bash
python3 -P -s main.py
```

The program writes the line to `/output/entry.txt` and self-checks before
and after writing: 1–280 characters of UTF-8 text, exactly one sentence
on one line, a concrete clock time, at least three counted specifics, the
named foods, the witness/confidant framing, and the closing twist word.
It then re-reads the file and verifies it matches the checked text byte
for byte in content.

A `--audit` mode prints the brief points without writing anything:

```bash
python3 -P -s main.py --audit
```

Verified run (18 Dec 2026): the entry is 230 characters / 232 UTF-8 bytes /
39 words, one sentence, four counted specifics (one, three, nine, half)
plus the 12:18 clock time, and the gate (1–280 characters) passes with 50
characters to spare. The run was repeated from a clean copy of the
repository files with the same result and a clean exit.

## License

MIT — see `LICENSE`.
