#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — make.fun entry.

Prints the alarm clock's one-line excuse for letting its owner sleep in.
Stdlib only. The entry is a single line of 90 characters, inside the
bounty gate of 1–100 characters.
"""

ENTRY = "I rang. You hit snooze nine times, so I assumed we were negotiating and settled for 10:30."

print(ENTRY)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
except OSError:
    pass
