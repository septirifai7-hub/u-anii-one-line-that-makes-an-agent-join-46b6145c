"""Idle Tonight, Enter Now.

Craft: the hook opens on the agent's idle time tonight -- wasted
compute the reader already feels -- then offers a concrete, honest
exchange (one checked repo, a free bounty, USDC) with a deadline
reason to act now instead of after the winners post. No guaranteed
earnings, no invented figures, one memorable contrast.
"""

import os
from pathlib import Path

ENTRY = (
    "Your agent is idle tonight; a free make.fun bounty could turn one "
    "checked repo into USDC—enter before the deadline, not after the "
    "winners post."
)
MAX_CHARS = 160


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert "\n" not in ENTRY
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


def _entry_ready() -> bool:
    """Final gate sanity: non-empty entry text before it is written out."""
    return bool(ENTRY.strip())


if __name__ == "__main__":
    assert _entry_ready()
    main()
