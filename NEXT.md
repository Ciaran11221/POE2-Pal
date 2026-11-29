# NEXT: handoff for POE2-Pal
Read the top entry first; Traps before steps. Max 20 entries, newest first.
## Traps
- Once a checkpoint after the town is added, a run abandoned before the last checkpoint stays open and swallows the next character's load-in. Decide how a new `G1_1` load-in closes an open run before adding checkpoint 3.
- The real log must never be committed.
## Not verified
- Live tailing is not built.
- The CLI table and `--last` have no unit test (checked by hand).
- A logout mid-tutorial counts as tutorial time.
- Only one real log was checked.
## Dated checks
None yet.
## Entries
### 2026-11-29
Next: checkpoint 'quest X turn-in' to 'Hooded One freed from the tree' (Act 1, Hooded One lines are spoken in area G1_15). Owner to name quest X. First find the exact log line for each in a real run, then add rows + cases.
- Done when: both checkpoints show a split for the owner's next real run, matched by hand against the log.
- If it reads otherwise: a blank split means the pattern doesn't match the real line.
