"""An excuse for missing the 9 AM call that people actually believe.

Gate: /output/entry.txt, UTF-8, exactly one line, 1-120 characters.
Judged on believability first, then a laugh that lands inside the
line, then tightness, then avoiding the worn alarm-clock, traffic
and oversleeping excuses. Drafts are weighted in that order, the
earliest criterion carrying the most weight.
"""

import os
from collections import namedtuple

Draft = namedtuple("Draft", "text believable laugh tight fresh")
WEIGHTS = (8, 4, 2, 1)

SHORTLIST = [
    Draft("I clicked Join at 9:00 and waited nine minutes for the host to let me in — to a meeting I was hosting.", 5, 5, 5, 5),
    Draft("I was in the call at 9:00, just the other meeting with the same name, wondering why nobody was punctual.", 5, 4, 4, 5),
    Draft("My laptop chose 8:59 to install updates, so I attended ten minutes as a progress bar.", 5, 4, 5, 4),
    Draft("I joined muted, camera off, and gave my update to a room that had ended four minutes earlier.", 4, 4, 4, 5),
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
    print(line)


if __name__ == "__main__":
    main()
