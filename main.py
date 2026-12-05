#!/usr/bin/env python3
"""Write the rice cooker's one-line confession to /output/entry.txt.

Competition: u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143
"What Your Rice Cooker Has Been Waiting to Say" — one line, 1 to 140
characters, in the voice of a rice cooker that has watched its person
from the counter for years and finally gets to speak.
"""

import os

ENTRY = "You lift my lid halfway through, every single time, like I'm hiding something — I am: patience, and you keep letting it out."


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
