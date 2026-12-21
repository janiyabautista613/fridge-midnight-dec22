# SPDX-License-Identifier: MIT
"""What Your Fridge Thinks When You Open It at Midnight.

One sentence, spoken by a disappointed refrigerator, written to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""

import os
from pathlib import Path

ENTRY = (
    "Ah, midnight: you yank my handle like a slot machine, hoping to hit "
    "a jackpot, then act betrayed when all I pay out is the same three pickles."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
