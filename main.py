#!/usr/bin/env python3
"""Write the First $1,000 Playbook plan to /output/entry.txt.

Standard library only. The plan is a fixed, concrete text: it sells
5-page websites with a booking form to local tradespeople who have
none, at $250 each, with day-by-day arithmetic that reaches $1,000
in seven days.
"""

import os

PLAN = (
    "Make $1,000 in 7 days selling websites to local tradespeople who have none. "
    "Day 1: your AI agent finds 150 plumbers and electricians on Google Maps "
    "with no website, then writes each a personal email offering a 5-page site "
    "with a booking form for $250. Cost to start: $0 \u2014 free agent, Gmail, "
    "and a free site builder. Day 2: send all 150 emails; expect about 12 replies. "
    "Day 3: take video calls, close 4 clients, collect a $125 deposit from each "
    "by bank transfer \u2014 $500 in. Days 4-5: the agent builds all four sites "
    "from each client's photos and services; you review each for 30 minutes. "
    "Days 6-7: deliver and collect the $125 balance from each \u2014 $500 more. "
    "Total: 4 x $250 = $1,000, in the bank by Day 7. If only 2 close, repeat "
    "the outreach on Day 3: 300 emails still cost $0. First action today: list "
    "20 tradespeople near you with no website."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PLAN)


if __name__ == "__main__":
    main()
