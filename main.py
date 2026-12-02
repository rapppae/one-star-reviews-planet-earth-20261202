"""Entry for make.fun bounty "One-Star Reviews of Planet Earth".
Entry text (revised v2): One star. Great views, but it rains on laundry day, everything alive is trying to eat you, and the landlord never fixes the weather.
Limit: Less than 160 characters. No trailing newline is written.
"""
import os
ENTRY = "One star. Great views, but it rains on laundry day, everything alive is trying to eat you, and the landlord never fixes the weather."
def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
if __name__ == "__main__":
    main()
