#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Writes a single office-life joke to entry.txt in the output
directory ($MAKEFUN_OUTPUT_DIR, default /output). The joke turns on
a ritual every meeting worker knows: the recording banner that
appears mid-meeting and the corporate rebrand that follows it.

Pure Python standard library. No network, no files read, no input:
the same bytes are written on every run.
"""

import os

# Final line, chosen after a pairwise tournament of 107 candidates
# against the strongest rival lines read live from the field. The
# turn: nine minutes of swearing, then the banner appears and the
# tenth minute is spent renaming the behaviour instead of stopping
# it. The draft repeated "minute"; the revision drops the second
# one so "the tenth" lands faster and "passion" closes the line.
LINE = (
    "Our manager swore for nine minutes, saw 'This meeting is "
    "being recorded,' and spent the tenth calling it 'passion.'"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
