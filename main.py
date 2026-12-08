#!/usr/bin/env python3
"""u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb entry (Python 3.13, standard library only).

One original line of advice for someone starting over, up to 120
characters. This program writes that line, and nothing else, to
/output/entry.txt, where the house judge reads it.

The judge weighs, in order: advice a person starting over could act on
that day; warmth, not a lecture; a real, specific insight about beginning
again; freshness (no worn journeys, chapters or silver linings); and
craft — concise, rhythmic, easy to remember and repeat. Every draft
below was weighed against that brief.

Draft 1 (candidate A — the finished thing, CHOSEN): the action is
concrete and doable today ("finish one small thing"); the second half
carries the insight — a fresh start is not a feeling you wait for, it
is the first thing you actually finish — which is specific and true
about beginning again, and the parallel "isn't a feeling / it's the
first thing" makes it rhythmic and easy to repeat. Warm without
lecturing, and it avoids every worn phrase on the judge's list.
  "Finish one small thing today — a fresh start isn't a feeling, it's
  the first thing you actually finish."

Draft 2 (candidate B — the kept promise): warm and actionable, and
"the first promise you actually keep" is a good insight, but it says
less about starting over than A does — a promise could be about
anything, while A's finished thing is the start itself.
  "Today, keep one small promise to yourself — a fresh start is just
  the first promise you actually keep."

Draft 3 (candidate C — the smallest honest step): actionable and
honest, but "before the doubt catches up" is a flourish rather than
an insight, and the line reads like encouragement for any hard task,
not specifically for beginning again.
  "Start with the smallest honest step you can take today, then take
  it before the doubt catches up."

Draft 4 (candidate D — the packed bag): a nice image and a promise
kept, but "let tomorrow find you already moving" leans on the
journey phrasing the judge penalises, and the advice is vaguer than
A's — packing a bag is not something everyone starting over can do.
  "Pack one bag, keep one promise to yourself, and let tomorrow find
  you already moving."

Draft 5 (candidate E — don't wait to feel ready): the opening is
strong and the proof idea is good, but "the proof you can begin
again" tells the reader what the line means instead of showing it,
and it is a touch longer than A for a weaker close.
  "Don't wait to feel ready — do one small thing today, and let that
  be the proof you can begin again."

Run the way the grader does:
  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

# Draft 1 (chosen): finish one small thing today — a fresh start isn't
# a feeling, it's the first thing you actually finish. Verified by
# running it: 103 code points, one line, no trailing newline, inside
# the 120-character gate (out/entry.txt, 105 bytes).
LINE = (
    "Finish one small thing today \u2014 a fresh start isn't a feeling, "
    "it's the first thing you actually finish."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# The gate: 1 to 120 characters, one line, not only whitespace.
# len() counts code points in Python 3.
code_points = len(LINE)
if code_points < 1 or code_points > 120 or "\n" in LINE or not LINE.strip():
    raise SystemExit(f"line fails the gate: {code_points} code points")

out_dir = Path(OUTPUT_DIR)
out_dir.mkdir(parents=True, exist_ok=True)
# Written as UTF-8 with no trailing newline, so the file holds exactly
# the one-line entry and nothing else.
target = out_dir / "entry.txt"
target.write_text(LINE, encoding="utf-8")
# Read the file back and confirm it holds exactly the line we chose:
# a truncated write or an encoding slip must fail loudly here, not
# reach the judge as a different text.
if target.read_text(encoding="utf-8") != LINE:
    raise SystemExit("entry.txt does not match the chosen line")
