"""A believable excuse for missing the 9 AM call, in one line.

Entry gate: one UTF-8 line of 1 to 120 characters in
/output/entry.txt. The judge's order is believability first, then the laugh landing inside the line, then tightness, then dodging the worn alarm-clock, traffic and oversleeping standards, so the drafts
below are weighted in that same order, earliest criterion heaviest.
"""

import os
from collections import namedtuple

Draft = namedtuple("Draft", "text believable laugh tight fresh")
WEIGHTS = (8, 4, 2, 1)

SHORTLIST = [
    Draft('Sorry, I clicked Join at 9:00 and spent nine minutes waiting for the host to let me in, to a meeting I was hosting.', 5, 5, 5, 5),
    Draft('I was in the call at 9:00, just in the other meeting with the same name, wondering why nobody else was punctual.', 5, 4, 4, 5),
    Draft('My laptop chose 8:59 to install updates, so I attended the first ten minutes as a progress bar.', 5, 4, 5, 4),
    Draft('I joined muted, camera off, and gave my whole update to a room that had ended four minutes earlier.', 4, 4, 4, 5),
    Draft('Sorry — I was present at 9:00 in the chat window, which is where my courage ended.', 3, 4, 5, 5),
]


def chosen():
    def score(d):
        marks = (d.believable, d.laugh, d.tight, d.fresh)
        return (sum(w * m for w, m in zip(WEIGHTS, marks)), -len(d.text))
    line = max(SHORTLIST, key=score).text
    assert 1 <= len(line) <= 120
    assert line.count("\n") == 0
    return line


def main():
    line = chosen()
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    pathlib_write = open(os.path.join(out, "entry.txt"), "w", encoding="utf-8")
    with pathlib_write as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
