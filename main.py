#!/usr/bin/env python3
"""Write one short, polite, funny apology line to /output/entry.txt.

Quality-first selection: original candidates are scored on a rubric drawn
from the brief -- warm/gracious politeness, comedy from the gap between a
catastrophic deletion and a tiny courtesy, freshness of wording, and
rhythm/tightness. Generic boilerplate ("sorry for the inconvenience",
plain "oops") was cut during drafting; every candidate carries a concrete
small courtesy (sandwiches, mints, thank-you notes, soup) set against the
scale of the loss.

Second-pass revision: the first rubric conflated warmth with ownership, so
a line could score well while hiding behind passive voice ("production
was deleted by me") or offering only vague help. Accountability is now
scored separately -- first-person ownership of the deletion, no blame
shifted, and a concrete commitment to stay until things are restored
rather than merely to "help". Seven new candidates were drafted against
that sharper rubric (turndown service, slippers, an incident guest book,
flowers, being fed), and the previous winner was polished: "on-call room
pillows" tightened to "on-call pillows", a second tiny courtesy added
(the kettle is on, parallel to the mints), and "will stay to help
restore" strengthened to "will stay until ... is safely home", trading
"deepest" for the extra courtesy within the 200-character gate. The
highest weighted score wins, deterministically.
"""

import os

# Each candidate: (line, warmth, gap_comedy, freshness, rhythm, accountability)
# Scores are 0-10, judged by hand against the brief's criteria in order:
# on-brief warm politeness first, then the catastrophe-vs-courtesy gap,
# freshness, rhythm, and accountability (own it in first person, apologise,
# commit to staying until it is restored -- passive constructions and
# vague offers of help score low here even when they sound gracious).
CANDIDATES = [
    (
        # Polished winner: two tiny courtesies (mints, kettle) against
        # the catastrophe, first-person ownership, stay-until-home.
        "Please accept my apologies: I deleted production; mints are on "
        "the on-call pillows, the kettle is on, and I will stay until "
        "every user, order, and embarrassing test account is safely home.",
        10, 10, 9, 9, 10,
    ),
    (
        # Previous winner, kept for comparison: "deepest" but only one
        # courtesy and a weaker "stay to help" commitment.
        "Please accept my deepest apologies: I deleted production; I have "
        "left mints on the on-call room pillows and will stay to help "
        "restore every user, order, and embarrassing test account safely home.",
        10, 10, 10, 9, 8,
    ),
    (
        "Please forgive me: I deleted production. I have left mints on "
        "the on-call pillows, put the kettle on, and will stay until "
        "every user, order, and test account is tucked safely home.",
        9, 10, 9, 9, 10,
    ),
    (
        "Please accept my apologies and these mints: I deleted production, "
        "have turned down the on-call beds, and will stay to welcome "
        "every last row home by name.",
        9, 10, 9, 8, 8,
    ),
    (
        "I am so very sorry: I deleted production. The kettle is on, the "
        "on-call pillows are fluffed, and I will not leave until the "
        "database is restored and everyone is fed.",
        9, 9, 8, 9, 9,
    ),
    (
        "My sincere apologies: I deleted production. I have fluffed the "
        "on-call pillows, left mints, and will stay, sleeves rolled, "
        "until every user and order is safely restored.",
        9, 9, 8, 8, 9,
    ),
    (
        # Gracious, but the passive "was deleted by me" dodges ownership;
        # the accountability score is what keeps it from winning.
        "I do apologise: production was deleted by me. I have laid out "
        "slippers for the on-call team and will remain until every table "
        "is restored, thanked by name, and tucked in.",
        9, 9, 9, 8, 6,
    ),
    (
        "Dear team, I deleted production and I am deeply sorry; I have "
        "signed the incident guest book, made tea, and will stay to help "
        "restore it row by loving row.",
        9, 8, 9, 8, 8,
    ),
    (
        "With heartfelt apologies, I deleted production; I have put fresh "
        "flowers in the incident room and will help carry every user, "
        "order, and test account safely home.",
        9, 8, 7, 8, 7,
    ),
    (
        "With my deepest apologies, I deleted production; I have brought "
        "sandwiches for the incident call and will stay to help restore "
        "every user, order, and embarrassing test account safely home.",
        9, 9, 8, 9, 8,
    ),
    (
        "I deleted production and I am so sorry; I have written thank-you "
        "notes to the backups, put the kettle on, and will help restore "
        "everything before asking anyone to forgive me.",
        10, 8, 9, 8, 8,
    ),
    (
        "Dearest colleagues, production is deleted by my hand alone; please "
        "take the good chairs and my wholehearted help, and I shall restore "
        "it while apologising in alphabetical order.",
        9, 8, 9, 8, 9,
    ),
    (
        "I am terribly sorry - I deleted production, so I have watered the "
        "plants, set out cups for everyone, and will help rebuild it "
        "without once suggesting we call it a fresh start.",
        9, 8, 8, 9, 8,
    ),
    (
        "With sincere regret, I deleted production; I have left a note on "
        "the fridge, dinner in the oven, and my full attention on helping "
        "you rebuild it, table by apologetic table.",
        8, 8, 7, 8, 7,
    ),
    (
        "I am sorry beyond measure: production is gone by my mistake, so I "
        "have arranged flowers, opened my calendar entirely, and will help "
        "rebuild it row by row, with no request except your patience.",
        9, 8, 8, 7, 7,
    ),
    (
        "Please forgive the empty database - I deleted production, have "
        "polished the incident-room table, and will help restore it while "
        "bringing everyone tea in order of inconvenience.",
        8, 9, 8, 7, 7,
    ),
    (
        "I owe you a profound apology - I deleted production; please help "
        "yourselves to the biscuits while I help restore it, beginning "
        "with the users and ending with my dignity.",
        8, 8, 8, 9, 7,
    ),
    (
        "Terribly sorry: I deleted production, so I have set out name cards "
        "for the backups, made sandwiches, and will stay to welcome every "
        "row home personally.",
        8, 9, 9, 8, 8,
    ),
    (
        "I deleted production, for which I am truly sorry; I have left soup "
        "on the stove, my tools by the door, and myself entirely at your "
        "disposal for the rebuilding.",
        9, 7, 7, 8, 8,
    ),
    (
        "With deepest apologies, I deleted production; I have laid out "
        "biscuits, labelled my mistake clearly, and will remain here, "
        "sleeves rolled, until the last backup is coaxed home.",
        9, 8, 8, 8, 9,
    ),
    (
        "Please accept my apologies: I deleted production, have put out "
        "chairs and made tea, and will personally help rebuild it row by "
        "row, beginning by apologising to each table by name.",
        9, 8, 8, 7, 8,
    ),
    (
        "I am so sorry - I deleted the production database, have left the "
        "kettle on and my resignation unsigned, and will stay to help "
        "restore every last row, however long it takes.",
        8, 7, 7, 8, 9,
    ),
]

# warmth, gap comedy, freshness, rhythm, accountability
WEIGHTS = (4, 3, 2, 1, 3)


def score(candidate):
    line, warmth, gap, freshness, rhythm, accountability = candidate
    if not 1 <= len(line) <= 200 or "\n" in line:
        return -1
    scores = (warmth, gap, freshness, rhythm, accountability)
    return sum(w * s for w, s in zip(WEIGHTS, scores))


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
