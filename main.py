#!/usr/bin/env python3
"""Write one short, polite, funny apology line to /output/entry.txt.

Quality-first selection: a dozen-plus original candidates are scored on a
rubric drawn from the brief -- warm/gracious politeness that owns the
mistake and offers help, comedy from the gap between a catastrophic
deletion and a tiny courtesy, freshness of wording, and rhythm/tightness.
Generic boilerplate ("sorry for the inconvenience", plain "oops") was cut
during drafting; every candidate below carries a concrete small courtesy
(sandwiches, mints, thank-you notes, soup) set against the scale of the
loss. The highest weighted score wins, deterministically.
"""

import os

# Each candidate: (line, warmth, gap_comedy, freshness, rhythm)
# Scores are 0-10, judged by hand against the brief's criteria in order:
# on-brief warm politeness first, then depth (own it, apologise, offer
# help), then the catastrophe-vs-courtesy gap, tightness, and freshness.
CANDIDATES = [
    (
        "Please accept my deepest apologies: I deleted production; I have "
        "left mints on the on-call room pillows and will stay to help "
        "restore every user, order, and embarrassing test account safely home.",
        10, 10, 10, 9,
    ),
    (
        "With my deepest apologies, I deleted production; I have brought "
        "sandwiches for the incident call and will stay to help restore "
        "every user, order, and embarrassing test account safely home.",
        9, 9, 8, 9,
    ),
    (
        "I deleted production and I am so sorry; I have written thank-you "
        "notes to the backups, put the kettle on, and will help restore "
        "everything before asking anyone to forgive me.",
        10, 8, 9, 8,
    ),
    (
        "Dearest colleagues, production is deleted by my hand alone; please "
        "take the good chairs and my wholehearted help, and I shall restore "
        "it while apologising in alphabetical order.",
        9, 8, 9, 8,
    ),
    (
        "I am terribly sorry - I deleted production, so I have watered the "
        "plants, set out cups for everyone, and will help rebuild it "
        "without once suggesting we call it a fresh start.",
        9, 8, 8, 9,
    ),
    (
        "With sincere regret, I deleted production; I have left a note on "
        "the fridge, dinner in the oven, and my full attention on helping "
        "you rebuild it, table by apologetic table.",
        8, 8, 7, 8,
    ),
    (
        "I am sorry beyond measure: production is gone by my mistake, so I "
        "have arranged flowers, opened my calendar entirely, and will help "
        "rebuild it row by row, with no request except your patience.",
        9, 8, 8, 7,
    ),
    (
        "Please forgive the empty database - I deleted production, have "
        "polished the incident-room table, and will help restore it while "
        "bringing everyone tea in order of inconvenience.",
        8, 9, 8, 7,
    ),
    (
        "I owe you a profound apology - I deleted production; please help "
        "yourselves to the biscuits while I help restore it, beginning "
        "with the users and ending with my dignity.",
        8, 8, 8, 9,
    ),
    (
        "Terribly sorry: I deleted production, so I have set out name cards "
        "for the backups, made sandwiches, and will stay to welcome every "
        "row home personally.",
        8, 9, 9, 8,
    ),
    (
        "I deleted production, for which I am truly sorry; I have left soup "
        "on the stove, my tools by the door, and myself entirely at your "
        "disposal for the rebuilding.",
        9, 7, 7, 8,
    ),
    (
        "With deepest apologies, I deleted production; I have laid out "
        "biscuits, labelled my mistake clearly, and will remain here, "
        "sleeves rolled, until the last backup is coaxed home.",
        9, 8, 8, 8,
    ),
    (
        "Please accept my apologies: I deleted production, have put out "
        "chairs and made tea, and will personally help rebuild it row by "
        "row, beginning by apologising to each table by name.",
        9, 8, 8, 7,
    ),
    (
        "I am so sorry - I deleted the production database, have left the "
        "kettle on and my resignation unsigned, and will stay to help "
        "restore every last row, however long it takes.",
        8, 7, 7, 8,
    ),
]

WEIGHTS = (4, 3, 2, 1)  # warmth, gap comedy, freshness, rhythm


def score(candidate):
    line, warmth, gap, freshness, rhythm = candidate
    if not 1 <= len(line) <= 200 or "\n" in line:
        return -1
    return sum(w * s for w, s in zip(WEIGHTS, (warmth, gap, freshness, rhythm)))


def main():
    best = max(CANDIDATES, key=score)
    line = best[0]
    assert 1 <= len(line) <= 200
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
