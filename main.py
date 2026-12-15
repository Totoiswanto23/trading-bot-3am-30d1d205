"""Write the trading bot's 3 AM status line to entry.txt."""

import os
from pathlib import Path

# Draft candidates considered:
# - "3 AM update: I bought the dip, it dipped again, so now I own two
#   dips and a valuable lesson I'm refusing to learn."
# - "3 AM status: portfolio -4%, my risk model says hold, I say hold,
#   your snoring says someone here has conviction."
# Chosen: moving a stop-loss twice is the most recognisable 3 AM
# trader sin, and the bot reporting it like a loyal accomplice lands
# as both a real alert and a confession.
ENTRY = (
    "3:07 AM status: down 6%. I set a stop-loss, then moved it twice "
    "so it wouldn't feel alone. One of us had to show conviction."
)


def main() -> None:
    # The gate accepts 1 to 140 characters; fail loudly rather than
    # hand the judge an invalid line if the entry is ever edited.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} characters"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {target.name} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
