# POE2-Pal

Reads the Path of Exile 2 game log (`Client.txt`) and times campaign segments from its timestamps.

Real log files are never committed: they contain other players' names, chat and server IPs. Tests use made-up log lines.

## Use

```text
python poe2pal.py
```

Example output (made-up times):

```text
Run                Start  Clearfell Encampment  Total
  1  2026/01/05 18:02:11                  2:31   2:31
  2  2026/01/05 19:40:05                  1:58   1:58
2 runs (2 finished)
```

Each column after `Start` is the time since the previous checkpoint. `Total` is the time from load-in to the last checkpoint reached. `--last N` shows only the newest N runs.

Checkpoints live in `checkpoints.json`.
