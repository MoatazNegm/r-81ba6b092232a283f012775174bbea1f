"""Stand-in for the rig (read only): one unit, a hub and the other unit, on a made-up clock. No waiting, no network."""
import os
import watch

class Clock:
    """Takes the place of the time module inside watch.py."""
    def __init__(self):
        self.t = 1000.0
    def monotonic(self):
        return self.t

class Svc:
    """What all hubs of the unit share. copies: when a pair of copies was started."""
    def __init__(self, clock):
        self.clock, self.copies = clock, []
    def copy_twice(self, why, again):
        self.copies.append(self.clock.t)

def run(env, silences, length, hubs=1, start=1000.0):
    """env: the unit's settings (UNIT_...). silences: [(from, to)], seconds from the start in which the other unit says
    nothing. Returns the seconds from the start at which the unit began a pair of copies."""
    kept, real = {k: v for k, v in os.environ.items() if k.startswith("UNIT_")}, watch.time
    clock = Clock()
    clock.t = start
    for k in kept:
        del os.environ[k]
    os.environ.update({k: v for k, v in env.items() if k.startswith("UNIT_")})
    watch.time = clock
    try:
        svc = Svc(clock)
        pairs = [watch.Pair(svc) for _ in range(hubs)]
        beat, heard, t = pairs[0].t["beat"], 0.0, 0.0
        while t <= length:
            clock.t = start + t
            if not any(a <= t < b for a, b in silences):
                heard = t
            for p in pairs:
                p.watch_other({"far": {"seen_ago": t - heard}})
            t = round(t + beat, 3)
        return [c - start for c in svc.copies]
    finally:
        watch.time = real
        for k in [k for k in os.environ if k.startswith("UNIT_")]:
            del os.environ[k]
        os.environ.update(kept)
