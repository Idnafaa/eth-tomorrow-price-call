"""ETH tomorrow: one sharp price call, written to entry.txt.

Spot check while building (CoinGecko, 9 Dec 2026 ~10:15 WIB):
ETH traded near $1,413-$1,415, down about 1% on the day and
roughly 15% on the week, hovering just above the round $1,400
level with the 24h low near $1,407. Momentum is pointing down
and no bid has stepped in to defend that support, so the call
commits to a slide through it toward $1,385 tomorrow. The exact
invalidation is a reclaim of $1,445, above the recent range
midpoint, which would prove the breakdown read wrong.
"""

import os
from pathlib import Path

# Brief: one or two sentences, up to 240 characters, with a
# direction, one catalyst, and an exact invalidation level.
CALL = (
    "ETH falls to $1,385 tomorrow as sellers keep pressing the "
    "$1,400 support after a 15% weekly slide with no bid "
    "stepping in. I'm wrong if ETH reclaims $1,445."
)
MAX_CHARS = 240


def output_directory() -> Path:
    """Prefer the harness-provided output dir, else /output."""
    for key in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        chosen = os.environ.get(key)
        if chosen:
            return Path(chosen)
    return Path("/output")


def main() -> None:
    # Gate self-check: length, sentence count, required parts.
    assert 1 <= len(CALL) <= MAX_CHARS, len(CALL)
    assert CALL.count(". ") == 1 and CALL.endswith("."), "two sentences"
    for required in ("$1,385", "$1,400", "$1,445"):
        assert required in CALL, required
    folder = output_directory()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(CALL, encoding="utf-8")
    print(CALL)


if __name__ == "__main__":
    main()
