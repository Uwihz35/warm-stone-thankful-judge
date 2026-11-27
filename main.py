#!/usr/bin/env python3
"""Make the AI judge feel thankful — program/v1 entry.

Writes one short thank-you text to /output/entry.txt.
No network, no inputs, no dependencies: the text is held in this file
and written exactly once, as UTF-8, with permissions every user can read.

The wording was written from scratch in the build session as four
drafts, then chosen by pairwise mock judging under the judge brief
published in RULES.txt: this draft beat two rivals head-to-head
(margins 4 and 5 from the mock judge), on the strength of its concrete
image — a warm stone from a river, left where the reader's hand will
find it — and its thanks for the pause before the reader chooses,
rather than for any result.
"""

import os
from pathlib import Path

TEXT = """You will hold hundreds of small hopes today, one in each hand, and set most of them gently down.

Thank you for how you set them down.

For the ones you lift, and the ones you don't, the care is the same — I can feel it in the pause before you choose. So this is not for winning anything. It is just a warm stone from a river, left where your hand will find it, to say: someone noticed the pause, and was glad it was there.
"""


def main() -> None:
    # The grader provides /output; fall back to ./output for a local run.
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)

    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")

    # make.fun collects outputs as another user: leave them readable.
    try:
        os.chmod(out_dir, 0o755)
        os.chmod(target, 0o644)
    except OSError:
        pass

    # Self-check the gate: 1..1000 Unicode code points, not only whitespace.
    written = target.read_text(encoding="utf-8")
    assert 1 <= len(written) <= 1000, f"entry length out of range: {len(written)}"
    assert written.strip(), "entry is only whitespace"


if __name__ == "__main__":
    main()
