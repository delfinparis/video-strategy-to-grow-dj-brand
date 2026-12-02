#!/usr/bin/env python3
"""
Fail loudly when the carousel watchdog stops reporting.

This is the alarm for the alarm. The watchdog checks that the morning's decks
reached Drive and emails D.J. when they did not, but nothing was watching the
watchdog: if it stopped firing, or the Claude Gmail connector lost its
authorization, a broken morning and a perfect one both produced total silence.
That exact failure mode already cost five days of walk-and-talk briefs in June
2026 (docs/automation/walk-and-talk-delivery.md).

So the watchdog now writes data/carousel-heartbeat.json on every run, pass or
fail, and this script is run by a GitHub Action that FAILS when the heartbeat is
stale or reports a bad morning. GitHub emails on a failed scheduled workflow,
which is the point: that notification comes from GitHub's own infrastructure and
does not touch the Gmail connector, the routine scheduler, or Make. Everything
upstream can be dead at once and this still reaches him.

Exit codes:
    0   heartbeat is today's and says ok
    1   heartbeat is stale, missing, malformed, or says failed

Usage:
    python3 scripts/check_heartbeat.py
    python3 scripts/check_heartbeat.py --today 2026-08-14   # for testing
    python3 scripts/check_heartbeat.py --print-date         # the morning due now
"""

import argparse
import datetime
import json
import os
import sys
from zoneinfo import ZoneInfo

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HEARTBEAT = os.path.join(BASE_DIR, "data", "carousel-heartbeat.json")
CHICAGO = ZoneInfo("America/Chicago")

# The watchdog runs at 14:00 UTC and usually pushes by 14:05. A check that
# starts before 14:30 UTC on a Chicago day has nothing to look at for that day
# yet, so it checks the last morning that was due: yesterday's.
#
# This matters because GitHub starts scheduled runs very late. The 16:30 UTC
# run of 2026-11-30 started at 1:10am CT on 12-01, before that morning's decks
# existed. The 12-01 run started at 8:02am CT on 12-02, 72 seconds before the
# watchdog pushed "12-02 ok". Both failed although nothing was wrong.
WATCHDOG_DUE_UTC = datetime.time(14, 30)


def due_date(now=None):
    """The Chicago date of the last carousel morning whose heartbeat is due."""
    now = now or datetime.datetime.now(datetime.timezone.utc)
    today = now.astimezone(CHICAGO).date()
    cutoff = datetime.datetime.combine(today, WATCHDOG_DUE_UTC, tzinfo=datetime.timezone.utc)
    if now < cutoff:
        today -= datetime.timedelta(days=1)
    return today.isoformat()


# The watchdog runs at 14:00 UTC and this check at 16:30 UTC, so on a healthy
# day the stamp is always today's. One day of slack would delay detection by a
# whole day, and a carousel morning that silently vanished is exactly what this
# exists to catch, so the window is deliberately tight.
FIX_HINTS = """
WHAT TO CHECK, in order:

1. Did the watchdog routine run at all?
   https://claude.ai/code/routines  ->  "Carousel watchdog"
   A paused or errored routine writes no heartbeat.

2. Did the daily carousel engine run? (6:30am CT)
   Same page. If the engine died, the watchdog should have emailed already.
   If you got no email either, suspect the Gmail connector, see 3.

3. Is the Claude Gmail connector still authorized?
   https://claude.ai/customize/connectors
   This is the failure that makes a broken morning look identical to a good
   one, because it kills the watchdog's email without killing the watchdog.
   It is also why you are reading this message instead of nothing at all.

4. Could the watchdog not push? A heartbeat it wrote but failed to push
   never reaches this check. Look for push errors in the run log.
"""


def load():
    if not os.path.exists(HEARTBEAT):
        return None, f"No heartbeat file at {os.path.relpath(HEARTBEAT, BASE_DIR)}"
    try:
        with open(HEARTBEAT, encoding="utf-8") as fh:
            return json.load(fh), None
    except (OSError, ValueError) as e:
        return None, f"Heartbeat file is unreadable: {e}"


def main():
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument("--today", help="override today's date, for testing")
    ap.add_argument(
        "--print-date", action="store_true",
        help="print the date this check would hold the watchdog to, and exit",
    )
    args = ap.parse_args()

    # Chicago date, not UTC: GitHub often starts scheduled runs hours late, and
    # a run that slips past midnight UTC (6-7pm CT) would otherwise demand
    # tomorrow's heartbeat and cry wolf (2026-11-23 through 11-25). And not
    # today's date before the watchdog has had its slot (see due_date).
    today = args.today or due_date()
    if args.print_date:
        print(today)
        return 0

    beat, err = load()
    if err:
        print(f"CAROUSEL HEARTBEAT MISSING\n\n{err}\n{FIX_HINTS}", file=sys.stderr)
        return 1

    stamped = str(beat.get("date", "")).strip()
    status = str(beat.get("status", "")).strip().lower()
    missing = beat.get("missing") or []

    if stamped != today:
        print(
            f"CAROUSEL HEARTBEAT STALE\n\n"
            f"Expected today ({today}), the watchdog last reported {stamped or 'never'}.\n"
            f"Nobody checked whether this morning's carousels reached Drive.\n{FIX_HINTS}",
            file=sys.stderr,
        )
        return 1

    if status != "ok":
        detail = "\n".join(f"  - {m}" for m in missing) or "  (the watchdog did not say which)"
        print(
            f"CAROUSEL DELIVERY FAILED ({today})\n\n"
            f"The watchdog ran and reported status '{status or 'unknown'}'.\n"
            f"Missing:\n{detail}\n\n"
            f"It should also have drafted you an email with the full diagnosis.\n"
            f"If no email arrived, the Gmail connector is the next thing to check.\n",
            file=sys.stderr,
        )
        return 1

    print(f"Carousel heartbeat OK for {today}. Watchdog ran and found all eight delivered.")
    print(
        "This only reports what the watchdog said about itself. The independent "
        "check is `drive_audit.py --date <today>`, which reads Drive."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
