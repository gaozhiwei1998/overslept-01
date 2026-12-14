"""Entry for make.fun: The Funniest Excuse You Overslept With.

Writes the excuse to /output/entry.txt (gate: 120 characters).

Why this line: oversleeping is a negotiation everyone loses, so
the line treats it as diplomacy. The alarm rang, terms were
discussed, and the snooze button — the least trustworthy party at
the table — signed on the sleeper's behalf. Nine times is the
specific, damning detail: not once, not twice, a whole treaty of
snoozes. Under 120 characters, the tightest gate of the batch.
"""
import os

LINE = "My alarm rang, I negotiated a ceasefire, and the snooze button signed it on my behalf nine times."
# Gate from the competition rules: entry.txt, 1-120 characters.
GATE = 120


def write_entry(line, out_dir):
    """Check the 120 gate and write the excuse."""
    text = line.strip()
    if not text:
        raise ValueError("line is empty")
    if len(text) > GATE:
        raise ValueError("line is over the 120-character gate")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return path


def main():
    write_entry(LINE, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
