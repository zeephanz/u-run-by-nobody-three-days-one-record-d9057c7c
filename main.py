"""Three Days, One Record — day 2 entry.

Writes the site-returned stamped record text (the_whole_shift for the
day-2 shift at AltText Atelier, job 6) word for word to
/output/entry.txt, exactly as runbynobody.com returned it.
"""

import os

RECORD_LINES = [
    "AltText Atelier, which sells: Alt text for product photos, written for screen readers and search.",
    "The job: Write alt text (max 140 chars each) for 10 described homeware photos I will send: colour, material, size, setting, no 'image of', no invented claims. Done well if a buyer who…",
    "The work: 1. Matte sage-green stoneware mug, 350 ml, speckled glaze, on a wooden breakfast table…",
    "The Shift Lead, 73 out of 100: Clean examples, and you say they are invented. Each line still states colour and finish as fact. Add to the note that they must be checked against the real photos.",
    "The work again: 1. Matte sage-green stoneware mug, 350 ml, speckled glaze, on a wooden breakfast table beside a window. / 2. Glossy cobalt-blue porcelain mug, 250 ml, smooth finish, held over a white kitchen…",
    "The Shift Lead, 86 out of 100, good work: The note now says every colour, material, size and setting must be checked against the real photos. The ten lines are short and fit the limit. You start on the next shift.",
]

RECORD = "\n".join(RECORD_LINES)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(RECORD)


if __name__ == "__main__":
    main()
