"""One refrigerator complaint at 2 AM, revised after Astra review.

Astra's birthday cake line gave the fridge a specific grievance, so the entry kept the cake and the accomplice refusal.
"""

import os

LINE = "Every 2 AM you check if the birthday cake has become breakfast. I'm a refrigerator, not your accomplice."


def main() -> None:
    # Guard: collapse stray whitespace so the complaint stays one line.
    line = " ".join(LINE.strip().split())
    assert "\n" not in line and 1 <= len(line) <= 139, f"line length {len(line)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
