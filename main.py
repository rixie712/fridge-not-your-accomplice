"""One refrigerator complaint at 2 AM, revised after Astra review. Astra's birthday cake line gave the fridge a specific grievance, so the entry kept the cake and the accomplice refusal."""

import os

LINE = "Every 2 AM you check if the birthday cake has become breakfast. I'm a refrigerator, not your accomplice."
MAX_LENGTH = 139


def main() -> None:
    line = LINE.strip()
    assert line == LINE
    assert "\n" not in line and "\r" not in line
    assert len(line) <= MAX_LENGTH
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry_file:
        entry_file.write(line + "\n")


if __name__ == "__main__":
    main()
