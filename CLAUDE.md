# POE2-Pal

| Path | Holds | Open when |
|---|---|---|
| `CLAUDE.md` | This map, commands, project rules | Always loaded |
| `NEXT.md` | Handoff: traps, not-verified list, next entry | Starting a task (`next`) |
| `QUEUE.md` | Idea queue with Done-when lines | He says "clear the queue" |
| `WORKLOG.md` | One row per merged PR | Adding a row after a merge |
| `README.md` | What the tool is, how to run it | Changing usage |
| `.gitignore` | Ignored files (real logs etc.) | Adding ignore rules |
| `poe2pal.py` | Log parser, timer and CLI table | Changing parsing or output |
| `checkpoints.json` | Checkpoint names and regex patterns | Adding or editing a checkpoint |
| `.github/workflows/test.yml` | CI: runs the unit tests on every push and PR | Changing CI |
| `tests/test_poe2pal.py` | Test runner over the case files | Changing test mechanics |
| `tests/build_index.py` | Builds `tests/cases/INDEX.md` | After adding or editing a case |
| `tests/cases/INDEX.md` | Generated list of cases | Looking for an existing case |
| `tests/cases/*.json` | Made-up log lines plus expected splits (7 files) | Adding a case for a bug or checkpoint |

| Command | Does |
|---|---|
| `python poe2pal.py` | Timing table for the default log |
| `python poe2pal.py --last 5` | Only the last 5 runs |
| `python poe2pal.py --log <path>` | Use a log at `<path>` |
| `python -m unittest discover -s tests -v` | Runs all tests |
| `python tests/build_index.py` | Rebuilds the case index |

## Project rules
- Real log content is never committed; test log lines are made up.
- A new checkpoint = a new row in `checkpoints.json` plus at least one case in `tests/cases/` that reaches it (the test fails otherwise), then `python tests/build_index.py`.
- Checkpoint patterns are Python regex `re.match`-ed (anchored) against the message after the `[LEVEL Client N] ` tag, so chat lines cannot trigger them.
- Times are wall clock from log timestamps.
- Ban safety: the script stays passive. It opens `Client.txt` read-only and never writes, truncates or locks it. It never attaches to the game process, reads its memory, hooks its window, or sends keys, clicks or chat. Any display is a separate window or the terminal. A plain read leaves the file open to other writers (checked 29 Nov 2026: another process appended while Python held it open).
