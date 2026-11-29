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
- No CI yet (#3): only local runs back the tests.
## Dated checks
None yet.
## Entries
### 2026-11-29: tutorial timer merged
Done: PR #2 squash-merged (closes #1). On the real log: 60 runs (60 finished), latest 2:12. 7 of 7 unittest methods pass. Code by Sonnet 5.5; Opus 5.5 fixed `--last` and the README example. CI issue #3 open, not built.
Next: #3 CI (one workflow file), then the quest X to Hooded One split (entry below). Settings: Sonnet 5.5 high for #3 (a brief with a done-when exists in the issue).
- Done when: see #3.
- If it reads otherwise: see #3.
### 2026-11-29
Next: checkpoint 'quest X turn-in' to 'Hooded One freed from the tree' (Act 1, Hooded One lines are spoken in area G1_15). Owner to name quest X. First find the exact log line for each in a real run, then add rows + cases.
- Done when: both checkpoints show a split for the owner's next real run, matched by hand against the log.
- If it reads otherwise: a blank split means the pattern doesn't match the real line.
