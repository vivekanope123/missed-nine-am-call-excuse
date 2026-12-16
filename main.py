"""An excuse for missing the 9 AM call that people actually believe.

Gate: /output/entry.txt, UTF-8, exactly one line, 1-120 characters.
Judged in order: a one-line excuse for that missed call, a morning
a real person could have lived, a laugh that lands inside the line,
tight wording with no backstory bolted on, and no worn alarm-clock,
traffic or oversleeping standards. Drafts are weighted in that
order. The previous own-lobby line judged well but sits beside a
near-identical waiting-room entry, so this pass moves to a fresher
concrete mishap: the recurring invite's stale link, clicked early,
attended faithfully — one week late.
"""

import os
from collections import namedtuple

Draft = namedtuple("Draft", "text believable laugh tight fresh")
WEIGHTS = (16, 8, 4, 2)

SHORTLIST = [
    # Tightened after the first run broke the 120 gate: the
    # empty room goes, "nodding" stays as the lived detail, and
    # last Tuesday now lands as the final words.
    Draft(
        "Sorry — I clicked the 9 AM link at 8:58 and spent "
        "eleven minutes nodding in last Tuesday's meeting.",
        5, 5, 5, 5,
    ),
    Draft(
        "Sorry, the invite said 9 AM and my laptop said 8 AM, "
        "so I trusted the one that let me make coffee.",
        5, 4, 5, 4,
    ),
    Draft(
        "Sorry — at 8:57 my toddler hid my charger, and I spent "
        "the call negotiating its release for three crackers.",
        4, 5, 5, 5,
    ),
    Draft(
        "Sorry, I presented my update to my own screen share "
        "for six minutes before noticing I had never clicked Join.",
        5, 4, 4, 4,
    ),
    Draft(
        "Sorry — I joined at 9:00 from my phone, then my cat "
        "sat on End Call like she had just been promoted.",
        4, 4, 5, 3,
    ),
]


def chosen():
    def score(d):
        marks = (d.believable, d.laugh, d.tight, d.fresh)
        return (sum(w * m for w, m in zip(WEIGHTS, marks)), -len(d.text))

    line = max(SHORTLIST, key=score).text
    assert 1 <= len(line) <= 120 and "\n" not in line
    return line


def main():
    line = chosen()
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(len(line), line)


if __name__ == "__main__":
    main()
