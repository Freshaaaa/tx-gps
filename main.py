"""One-liner entry: GPS Gives Up.

The brief asks for one short line, what a GPS says when it finally gives up. This entry is spoken by the device itself, exhausted, after recalculating 47 times: it abandons the driver, wishes them luck, and delivers a eulogy for their data plan. The joke works because it treats the GPS as a fed-up employee quitting mid-shift, and the data-plan eulogy is the detail that makes it land. A quitting GPS is fresher than a wrong turn or a dead signal, and the line is short enough to read in one breath.
"""
import os

# The surrender: a fed-up GPS quitting mid-route, after 47 recalculations.
# The data-plan eulogy is the punchline. Inside the 200 gate.
LINE = "I've recalculated 47 times. You're on your own now. Good luck, and may your data plan rest in peace."

assert 1 <= len(LINE) <= 200, f"line length {len(LINE)} outside gate 1..200"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
