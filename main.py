"""Entry for the make.fun bounty: The Funniest 2030 Prediction in One Line.

Writes one funny, realistic, wholesome one-line prediction about 2030
(at most 160 characters) to /output/entry.txt.
"""

import os

LINE = (
    "By 2030, a robot plumber will fix your leaking tap in ten minutes, "
    "then bill you for the hour it spends explaining why it was the "
    "last robot's fault."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
