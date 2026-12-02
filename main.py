#!/usr/bin/env python3
"""Print the worst excuse for replying 'k' to a three-paragraph message.

make.fun bounty entry: u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707
Gate: one line, up to 280 characters. Stdlib only.
The joke lands on the last clause: the "k" was an accident, and the
cowardice that follows is the real excuse.
"""

import os

EXCUSE = (
    "I read all three paragraphs, wrote a beautiful reply in my head, "
    "then my thumb slipped, hit send on 'k', and now I'm too scared to follow up."
)


def main() -> None:
    assert len(EXCUSE) <= 280, "excuse exceeds 280 characters"
    assert "\n" not in EXCUSE, "excuse must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
