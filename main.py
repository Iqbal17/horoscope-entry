"""Funniest One-Line Programmer Horoscope — entry program.

Writes one horoscope line to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output). The gate requires UTF-8 text of 1 to 159 characters, not only
whitespace; the judge is a comedy editor who ranks entries on horoscope
framing, a laugh-out-loud surprise, freshness, horoscope voice (second
person, a forecast), and real developer life — and punishes stock
material (it works on my machine, 404, coffee, turn it off and on)
and worn horoscope phrases.

Decision record — candidates weighed:
1. "Venus squares your standup: you will say 'almost done' for the
   fourth day in a row, and everyone will nod." (PICKED) Astrological
   framing up front, second person, a forecast about the days ahead,
   and the sting is a truth every developer recognises: the daily
   "almost done" lie, politely believed. No stock joke, no jargon to
   explain, and it sounds like a real horoscope until the last clause.
2. "The moon enters your sprint: your estimates will be wrong, but
   confidently, in front of the whole team." Also good framing and a
   true sting, but the joke is a single observation rather than a
   scene, and "estimates will be wrong" is a milder turn than the
   standup lie — less likely to make a developer laugh out loud.
3. "A senior dev will approve your PR without reading it, and you
   will spend the week wishing they had." Sharp, true, and funny —
   but it carries almost no horoscope framing (no sign, no stars, no
   forecast voice), so it loses on the judge's first and fourth
   criteria even though it wins on the second.
4. "Mercury in retrograde means your pull request will only be
   reviewed by someone who reads the first line of the diff."
   REJECTED: "Mercury in retrograde" is the single most worn phrase
   in horoscopes, which the judge explicitly punishes, and the joke
   itself is a flat observation with no surprise turn.

Pass 1 writes candidate 1. Pass 2 (revision) tightens its ending:
"for the fourth day in a row, and everyone will nod" becomes "for the
fourth day running, and the whole team will nod like they believe
you" — the nod is no longer a flat observation but the sting itself:
everyone knows the "almost done" is a lie and nods anyway. Same joke,
sharper last clause, still well under the 159-character cap.
"""

import os

LINE = (
    "Venus squares your standup: you will say 'almost done' for the "
    "fourth day running, and the whole team will nod like they believe you."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
