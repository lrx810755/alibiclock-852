#!/usr/bin/env python3
"""Write the one-line entry for the late-to-work excuse bounty.

The entry line is 152 characters, inside the 160-character limit.
"""

import os
from pathlib import Path

ENTRY = (
    "AlibiClock drafts your excuse at 8:52, tracks the late No. 47 bus, "
    "and texts your boss before you sprint in — I tested it today; "
    "he replied, 'Nice app.'"
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
