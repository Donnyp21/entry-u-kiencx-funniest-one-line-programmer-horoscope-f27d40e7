"""Funniest One-Line Programmer Horoscope — a single horoscope line,
159 characters or fewer, second person, forecast framing, coding work
at its centre.

v1: Mercury enters the deploy pipeline; the stars say ship Friday,
but the reviewer's silence says Monday's retro is about you. Avoids
the banned stock material (no coffee, no 404, no "works on my
machine", no reboot joke) and lands the sting in the last words.

REVISION (v1 -> v2): cut "this week" (the horoscope framing already
says it) and "code" before reviewer, and moved the sting one beat
earlier — "Monday's retro is already about you" lands the verdict
before the week even starts, which is the horoscope's job.
"""

import os

LINE = (
    "Mercury enters your deploy pipeline: the stars say ship it "
    "Friday, but your reviewer's silence says Monday's retro is "
    "already about you."
)

assert 1 <= len(LINE) <= 159, len(LINE)
assert LINE.strip() == LINE
assert "\n" not in LINE

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT") or "/output"
os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(f"wrote entry ({len(LINE)} chars)")
