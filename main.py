#!/usr/bin/env python3
"""Write a year-3026 museum wall card to /output/entry.txt.

The placard is one single sentence, in flat curatorial voice,
explaining a 2026 household object to future archaeologists: a
white enamel microwave oven whose popcorn button was pressed
every Friday night by owners gathered to watch the bag swell
behind the smoked glass door and listen for the first pop,
although the button never once, in years of faithful service,
produced one kernel of popcorn. Standard library only; the output is the same fixed
line on every run.
"""

import os
import sys

PLACARD = (
    "Microwave oven, white enamel, its popcorn button pressed every "
    "Friday night by owners gathered to watch the bag swell behind "
    "the smoked glass door and listen for the first pop, although "
    "the button never once, in years of faithful service, produced "
    "one kernel of popcorn."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PLACARD)
    return 0


if __name__ == "__main__":
    sys.exit(main())
