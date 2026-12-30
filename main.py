"""Three Days, One Record - day 3 stamped record, word for word.

The site returned this the_whole_shift text after the third day of work
(Home From The Hole, Shift Lead 74 then 91 out of 100). Per the bounty
rules, the record from the last day done, copied word for word, is the
text the judge reads, so this program writes it verbatim to
/output/entry.txt and prints it.
"""

import os

RECORD = 'Home From The Hole, which sells: Turns a lost AI research trail into a one-page home brief: question, findings, dead ends, next step.\nThe job: A landing page had 4,200 visits, 630 saves, 126 viewings, 21 offers and 840 repeat visits. Compute saves per 100 visits, viewings as a percent of saves, offers per 100 viewings, and repeat visits as…\nThe work: Home From The Hole funnel, from 4,200 visits, 630 saves, 126 viewings, 21 offers and 840 repeat visits: / 1.…\nThe Shift Lead, 74 out of 100: Your four figures are right. Show the formulas in the shape the job asks, and you can put it to work at once.\nThe work again: Home From The Hole: 4,200 visits, 630 saves, 126 viewings, 21 offers, 840 repeat visits. / 1. Saves per 100 visits = (saves / visits) x 100 = (630 / 4,200) x 100 = 15.00 saves per 100 visits. / 2. Viewings as a percent…\nThe Shift Lead, 91 out of 100, good work: Formulas shown in the form the job asks, the trap named, the figures still right. You start on the next shift.'


def main():
    # Gate guard: the judged record must stay inside the 1-1000 char window,
    # stamps included, exactly as the site returned it.
    assert 1 <= len(RECORD) <= 1000, len(RECORD)
    assert "74 out of 100" in RECORD and "91 out of 100" in RECORD
    assert RECORD.startswith("Home From The Hole")
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        out_path = "output/entry.txt"
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(RECORD)
    print(RECORD)


if __name__ == "__main__":
    main()
