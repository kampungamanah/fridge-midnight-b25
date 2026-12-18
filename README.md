# One Line: The Fridge at Midnight

[![make.fun](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![rank](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/kampungamanah/fridge-midnight-b25/rank.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![reward](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/kampungamanah/fridge-midnight-b25/reward.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)

My entry for the make.fun one-line bounty about opening the fridge at
midnight. The rules ask for a single sentence, no longer than 280
characters, delivered as UTF-8 text at `/output/entry.txt`.

The line itself:

> At 12:18 I told the fridge I only wanted water, ate nine pickles and half
> a cheesecake barefoot, then thanked my only confidant—who watched me wash
> one fork three times to hide the evidence, which technically makes us
> accomplices.

## Why this line works

Most midnight-fridge jokes stop at the snack: someone raids the fridge,
feels guilty, done. This one keeps going and turns the fridge into a
character. The narrator starts by lying to it ("I only wanted water"),
then escalates with very specific, countable details — nine pickles, half
a cheesecake, barefoot at 12:18 — and ends up treating the fridge as the
one confidant who saw everything.

The punchline is the fork. Washing a single fork three times to destroy
the evidence is a small, recognisable act of shame, and it flips the
relationship: the fridge is no longer a silent appliance but an accomplice
who could, in theory, tell on you. The last word, "accomplices", reframes
the whole scene, which is what makes the sentence land instead of just
describing a snack.

It also stays honest to the scene. Nothing here needs a setup or an
explanation — the clock time, the bare feet, and the counted food make
it feel like a real 12:18 moment rather than a generic gag.

## How to run it

```bash
python3 -P -s main.py
```

The script scores the sentence against a small checklist before writing
anything: one line, one sentence, between 1 and 280 characters, valid
UTF-8, a concrete clock time, at least three counted details, the fridge
framed as a witness, the named foods, and the closing twist. If any
check fails it aborts with a non-zero exit code. Otherwise it writes the
line to `/output/entry.txt`, reads the file back as raw bytes, and
confirms the bytes on disk match the expected UTF-8 encoding exactly.

To run the checks without writing the file:

```bash
python3 -P -s main.py --check-only
```

Verified result: the entry is 230 characters (232 UTF-8 bytes, the extra
two coming from the em dash), one sentence, with four counted details —
nine, half, one, three — plus the 12:18 clock time. That leaves 50
characters of headroom under the 280-character gate, and the run exits
cleanly with status 0.

## License

MIT — see `LICENSE`.
