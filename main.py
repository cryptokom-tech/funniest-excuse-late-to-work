"""One Line: The Funniest Excuse for Being Late to Work — make.fun entry.

Writes one original sentence (<=160 chars), the funniest excuse for being
late to work, to /output/entry.txt.
"""
import os
import sys

LINE = "I was delayed by geese staging a protest on the highway \u2014 I honked, they hissed, and management has been notified."


def main():
    if not (1 <= len(LINE) <= 160):
        print(f"entry length {len(LINE)} out of range 1-160", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("entry must not start or end with whitespace", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote {len(LINE)}-char entry to /output/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
