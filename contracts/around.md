# What is around these files (stubs in `sim.py`)

**Hub.** Every `beat` seconds the unit gets an answer from each hub and calls `Pair.watch_other(answer)` with it.
- `answer`: dict. `answer["far"]["seen_ago"]`: number, seconds since the hub last heard the other unit. It can be missing
  or `None` (never heard): then nothing is done.
- Sample: `{"far": {"seen_ago": 0.4}}`, `{"far": {"seen_ago": 93}}`, `{"far": {}}`, `{}`.

**svc.** One object per unit, shared by its `Pair` objects (one per hub).
- `svc.copy_twice(why: str, again: float) -> None`: copies the notes now and again `again` seconds later. Stub: `sim.Svc`,
  which only records the time.
- `svc.copy_due: bool` and `svc.copy_done_at: float` are set by `watch_other`. They do not exist at first.

**Settings.** Environment variables, read by `timers()` when a `Pair` is made. The rig starts its units with
`rig.MENV` as their environment and the hub with `rig.ENV`.

**`sim.run(env, silences, length, hubs=1)`** returns when pairs of copies began.
Sample: `sim.run({}, [(100, 200)], 600)` gives `[200]`.
