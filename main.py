"""make.fun bounty entry: "One-Star Reviews of Planet Earth".

Entry (v3): One star. Beautiful planet, terrible management: it rains on wash day, the Wi-Fi of nature is just mosquitoes, and nobody answers complaints.
Limit: one plain-text line, less than 160 characters.
The entry is written to entry.txt with no trailing newline.
"""

import os
from pathlib import Path

ENTRY = "One star. Beautiful planet, terrible management: it rains on wash day, the Wi-Fi of nature is just mosquitoes, and nobody answers complaints."


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
