"""POE2-Pal: time the Path of Exile 2 tutorial from the game log.

Reads Client.txt line by line and, for every new-character run, records the
time of each checkpoint listed in checkpoints.json. Output is checkpoint
names and timestamps only; log line contents are never printed.
"""
import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path

DEFAULT_LOG = (
    r"C:\Program Files (x86)\Steam\steamapps\common"
    r"\Path of Exile 2\logs\Client.txt"
)
DEFAULT_CHECKPOINTS = Path(__file__).resolve().parent / "checkpoints.json"
TIME_FORMAT = "%Y/%m/%d %H:%M:%S"
TIMESTAMP_LEN = 19

# The "[LEVEL Client N] " tag that precedes the message of a game line.
# Only the first occurrence counts, so a chat line cannot fake it.
_TAG = re.compile(r"\[[A-Za-z]+ Client \d+\] ")


class Checkpoint:
    def __init__(self, name, pattern):
        self.name = name
        self.regex = re.compile(pattern)


class Run:
    """One new-character run. times[i] belongs to checkpoints[i]; None = not reached."""

    def __init__(self, count):
        self.times = [None] * count

    @property
    def reached(self):
        return sum(1 for t in self.times if t is not None)

    @property
    def finished(self):
        return self.times[-1] is not None

    @property
    def start(self):
        return self.times[0]

    def splits(self):
        """Split for checkpoints[1:]; None where this or the previous one is unreached."""
        out = []
        for i in range(1, len(self.times)):
            if self.times[i] is None or self.times[i - 1] is None:
                out.append(None)
            else:
                out.append((self.times[i] - self.times[i - 1]).total_seconds())
        return out

    def total(self):
        reached = [t for t in self.times if t is not None]
        return (reached[-1] - self.times[0]).total_seconds()


def load_checkpoints(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    checkpoints = [Checkpoint(c["name"], c["pattern"]) for c in data["checkpoints"]]
    if not checkpoints:
        raise ValueError("no checkpoints defined")
    return checkpoints


def split_line(line):
    """Return (timestamp, message) or None if the line is not a timestamped game line."""
    try:
        stamp = datetime.strptime(line[:TIMESTAMP_LEN], TIME_FORMAT)
    except ValueError:
        return None
    tag = _TAG.search(line, TIMESTAMP_LEN)
    if tag is None:
        return None
    return stamp, line[tag.end():]


def parse_lines(lines, checkpoints):
    """Walk the log lines in order; return the list of runs."""
    runs = []
    current = None
    nxt = 0  # index of the next checkpoint the open run is waiting for
    for raw in lines:
        parsed = split_line(raw.rstrip("\r\n"))
        if parsed is None:
            continue
        stamp, message = parsed
        if current is None:
            if checkpoints[0].regex.match(message):
                current = Run(len(checkpoints))
                current.times[0] = stamp
                runs.append(current)
                nxt = 1
                if nxt == len(checkpoints):
                    current = None
        elif checkpoints[nxt].regex.match(message):
            current.times[nxt] = stamp
            nxt += 1
            if nxt == len(checkpoints):
                current = None
    return runs


def parse_log(path, checkpoints):
    with open(path, encoding="utf-8", errors="replace") as f:
        return parse_lines(f, checkpoints)


def format_duration(seconds):
    if seconds is None:
        return "-"
    seconds = int(round(seconds))
    hours, rest = divmod(seconds, 3600)
    minutes, secs = divmod(rest, 60)
    if hours:
        return f"{hours}:{minutes:02d}:{secs:02d}"
    return f"{minutes}:{secs:02d}"


def run_to_dict(run, checkpoints):
    return {
        c.name: (t.strftime(TIME_FORMAT) if t is not None else None)
        for c, t in zip(checkpoints, run.times)
    }


def format_table(runs, checkpoints, first_number=1):
    header = ["Run", "Start"] + [c.name for c in checkpoints[1:]] + ["Total"]
    rows = []
    for offset, run in enumerate(runs):
        rows.append(
            [str(first_number + offset), run.start.strftime(TIME_FORMAT)]
            + [format_duration(s) for s in run.splits()]
            + [format_duration(run.total())]
        )
    widths = [len(h) for h in header]
    for row in rows:
        widths = [max(w, len(cell)) for w, cell in zip(widths, row)]
    lines = []
    for row in [header] + rows:
        lines.append("  ".join(cell.rjust(w) for cell, w in zip(row, widths)))
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Time the PoE2 tutorial from the game log.")
    ap.add_argument("--log", default=DEFAULT_LOG, help="path to Client.txt")
    ap.add_argument("--checkpoints", default=str(DEFAULT_CHECKPOINTS),
                    help="path to checkpoints.json")
    ap.add_argument("--last", type=int, default=None, metavar="N",
                    help="show only the last N runs")
    args = ap.parse_args(argv)

    if not Path(args.log).is_file():
        print(f"error: log file not found: {args.log}", file=sys.stderr)
        return 1
    if not Path(args.checkpoints).is_file():
        print(f"error: checkpoints file not found: {args.checkpoints}", file=sys.stderr)
        return 1
    try:
        checkpoints = load_checkpoints(args.checkpoints)
    except (ValueError, KeyError, TypeError, re.error) as exc:
        print(f"error: bad checkpoints file: {exc}", file=sys.stderr)
        return 1

    runs = parse_log(args.log, checkpoints)
    shown = runs
    first_number = 1
    if args.last is not None and args.last >= 0:
        shown = runs[max(0, len(runs) - args.last):] if args.last else []
        first_number = len(runs) - len(shown) + 1
    if shown:
        print(format_table(shown, checkpoints, first_number))
    finished = sum(1 for r in runs if r.finished)
    print(f"{len(runs)} runs ({finished} finished)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
