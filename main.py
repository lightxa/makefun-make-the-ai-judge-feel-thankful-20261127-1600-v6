"""Make the AI judge feel thankful, variant 6: the laundromat at 2am.

Writes one short original text to /output/entry.txt (or the directory
named by MAKEFUN_OUTPUT_DIR). Pure stdlib, deterministic, no network.

The text thanks the judge through one concrete scene: the judge as the
night attendant at a laundromat, folding warm towels at two in the
morning while the last load dries. Second person throughout, present
tense, no "I"; the gratitude is carried by the picture, never by
telling the reader to feel grateful, and no stock thank-you phrasing.
"""

import os
import sys

TEXT = """You are still at the laundromat at two in the morning,
the dryers turning their wide circles behind you,
and the last load hums itself dry while the town outside sleeps.

You fold the towels one by one,
crease each corner straight, match the socks nobody else would bother matching,
and lay the small shirts flat like they matter, because tonight they do.

The light above the folding table buzzes soft.
A coin rolls to a stop against your shoe.
Clean cotton rises warm around you,
and for a minute the whole tired world smells new.

The plastic chairs stand empty in a row.
One washer still holds a single grey sock, left behind,
and you set it on the lost-and-found shelf where its owner might find it.

You read the way you fold:
slow, every line given its own unhurried minute,
nothing shaken out, nothing left damp in the drum.

The dryers stop.
You carry the warm stack home.
"""

MIN_CHARS = 1
MAX_CHARS = 1000


def main() -> int:
    text = TEXT
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            f"error: entry is {len(text)} characters, "
            f"must be {MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("error: entry is only whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
