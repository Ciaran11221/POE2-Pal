# POE2-Pal

Reads the Path of Exile 2 game log (`Client.txt`) and times campaign segments from its timestamps.

Real log files are never committed: they contain other players' names, chat and server IPs. Tests use made-up log lines.

## Use

```text
python poe2pal.py
```

Example output (made-up times):

```text
Run  Start     Tutorial -> Clearfell Encampment
1    18:02:11  00:21:40
2    19:40:05  00:19:12
```

Checkpoints live in `checkpoints.json`.
