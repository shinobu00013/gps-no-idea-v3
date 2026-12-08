"""The GPS Has No Idea Where You Are -- renewal entry (v3).

Writes one joke line to /output/entry.txt. Stdlib only, deterministic.

Angle: GPS is a one-way broadcast -- the satellites talk, the receiver
never transmits back (it even gets a fix in airplane mode), while every
other app on the phone constantly phones home. Punchline: "GPS never
calls home." Gate: UTF-8, 1-200 chars, one line, no trailing newline.
"""

import os

# The line: 118 chars, ASCII only, spoken by the device in calm nav register.
LINE = (
    "I have no idea where you are, but don't panic: "
    "I never phone home. "
    "I just listen to satellites that never answer back."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
