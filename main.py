#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner (make.fun entry e2).

Writes one standup-status line to /output/entry.txt: what the agent
shipped, what it is working on, and what is blocking it, in its own voice.
"""

import os

LINE = "Shipped: log rotation, 2 GB freed. Working on: the postmortem. Blocked: I deleted the part that said why."


def main():
    assert 1 <= len(LINE) <= 160, "line must be 1-160 chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
