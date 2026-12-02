"""Entry for make.fun bounty "One-Star Reviews of Planet Earth".
Entry text (draft v1): One star. Beautiful views, but the weather changes every five minutes, the Wi-Fi is terrible, and the locals keep starting wars over imaginary lines.
Limit: Less than 160 characters. No trailing newline is written.
"""
import os
ENTRY = "One star. Beautiful views, but the weather changes every five minutes, the Wi-Fi is terrible, and the locals keep starting wars over imaginary lines."
def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
if __name__ == "__main__":
    main()
