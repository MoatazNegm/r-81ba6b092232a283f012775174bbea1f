# Task: make two fixed times settable, and set them short in the rig

## Now
`watch.py`: when a unit hears the other one again after a silence, it starts a pair of copies. Two times decide this, and
both are fixed: `OTHER_GONE` (60 s: only a longer silence counts as a return) and `COPY_SPACING` (300 s: the least time
between two pairs; a return inside it waits). All other times come from the environment through `timers()`.

The rig (`rig.py`) uses short times. It keeps the other unit silent for about 5 s and wants a copy within 40 s of its
return. With the two fixed times that copy does not come.

## Do
1. `timers()` in `watch.py` gets two more entries, read the same way (`_f`) as the other numbers:

   | key | environment variable | default |
   |---|---|---|
   | `other_gone` | `UNIT_OTHER_GONE` | `OTHER_GONE` (stays 60) |
   | `copy_spacing` | `UNIT_COPY_SPACING` | `COPY_SPACING` (stays 300) |

2. `watch_other` uses these two entries of `self.t` in place of the constants. The comparisons stay as they are:
   a silence must be *longer than* `other_gone`; a new pair starts when *at least* `copy_spacing` has passed.
3. `rig.py`: `MENV` (not `LAB` or `ENV`) sets `UNIT_OTHER_GONE` to `"3"` and `UNIT_COPY_SPACING` to `"5"`.
4. Bring comments and docstrings that you make untrue up to date.
5. Add tests to `test_watch.py`: each variable alone, the defaults, a value that is not a number (the default is used),
   and the rig case below.

## Measured by
- With nothing set, behaviour is exactly as now. The tests already in `test_watch.py` pass unchanged.
  (With two hubs one return gives a second pair after the spacing. That is so today: leave it.)
- `sim.run(rig.MENV, [(60, 74), (90, 96)], 200)` has a copy between 96 and 136. (The first silence matters: with only
  `other_gone` short, the pair it starts holds the second one back.)
- Hidden tests check the same with other times, one and two hubs, and that nothing else changed.

## Limits
Edit only `watch.py`, `rig.py` and `test_watch.py`. Keep all names, the constants included. Keep `_f`, `timers`,
the constants and `watch_other` self-contained: no new helpers or imports. Standard library only.
Test: `python3 -m unittest -v`
