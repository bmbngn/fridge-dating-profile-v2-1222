#!/usr/bin/env python3
"""Your Fridge Writes Your Dating Profile — v2 resubmission entry.

Gate (kit RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 200
characters, not only white space. Judge brief: punchline first, then how
specific and surprising the fridge's observations are, then how
convincingly the appliance holds its voice.

Drafting notes (stage 1 — angle selection):
- v1 scored 0.428 (rank 3807/5159, paid 10) with a meal-prep audit:
  five lunches prepped Sunday, one eaten Monday, takeout by Wednesday,
  four left judging. The arithmetic was consistent, but meal-prep
  abandonment is the most obvious fridge observation in a field of
  five thousand, so v2 abandons that angle entirely rather than
  rewording it.
- The brief's own examples (wilted greens, three jars of mustard,
  mystery container at the back) are banned as angles: every entrant
  read the same brief, so those observations cannot surprise.
- Rejected candidates: a condiment census ("19 sauces, nothing to put
  them on — all seasoning, no substance") is funny but the
  condiment-only fridge is a stock joke; 3 a.m. shredded-cheese
  fistfuls eaten in the fridge light is a stock meme; a taped-over
  filter light ("he doesn't fix problems, he mutes them") has strong
  appliance voice but is about the appliance, not what is inside it,
  which the task asks for.
- Chosen angle: the fridge as unwilling custodian of an ex's leftover
  oat milk. It is a dating-profile red flag told through contents,
  which is exactly the task: the profile warns the next partner that
  the previous one is still, literally, in the fridge.
- Specificity beats generality: he does not merely keep the carton,
  he cleans around it and keeps it front and center — behaviour that
  proves devotion better than any adjective. "He doesn't drink oat
  milk" closes the innocent explanation (he likes it) in five words.
- Appliance voice: the fridge speaks in first person only at the end,
  where it redefines its own job — "I'm not his fridge, I'm cold
  storage for hope" — a punchline only a fridge can deliver, since
  cold storage is literally what it provides.
- Opening "Single, technically:" is the dating-profile frame and a
  small punchline up front; the closing line is the big one. The
  middle is pure evidence.
- Arithmetic/consistency audit: one carton, expired since April,
  still present — no competing numbers, no date that contradicts
  another claim, no age or count to trip over. Every fact can be
  true at once.

Revision notes (stage 2 — tightening pass):
- Read aloud, the first sentence needed duration, not just placement:
  "he cleans around" became "he still cleans around", so the
  behaviour is ongoing months after the April expiry, which is what
  makes "Single, technically" land as a warning rather than a quip.
- Cut candidates in this pass: "at eye level" after "front and
  center" (same picture twice, slows the evidence), "every week"
  (a schedule the fridge would know, but it competes with the April
  date as the time marker), and "her oat milk" for "his ex's oat
  milk" ("her" is ambiguous on a first read; the judge compares
  pairs quickly, so clarity wins over subtlety).
- Kept the em dash before the closing punchline instead of a comma:
  the pause separates the fridge's job description from its real
  one, and the final five words ("cold storage for hope") are the
  shortest, coldest phrase in the line, mirroring the appliance.
- Final check against the judge's three criteria, in order:
  punchline — "cold storage for hope", a fridge-only metaphor that
  reframes the whole profile; specific/surprising observation —
  cleaning around an ex's expired oat milk he does not drink;
  appliance voice — first-person fridge that knows its contents,
  its shelf layout, and its real function in this household.
- Length after revision is asserted in code against the 1..200
  gate; the line sits comfortably under the cap with no padding,
  because every clause either frames, evidences, or punches.
"""

import os

LINE = (
    "Single, technically: he still cleans around his ex's oat milk, front and "
    "center, expired since April. He doesn't drink oat milk. "
    "I'm not his fridge \u2014 I'm cold storage for hope."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"gate: {len(text)} chars, need 1..200"
    assert text.strip(), "gate: entry must not be only white space"
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
