"""One unit of a pair: its timers, and what it does when the other unit is heard again."""
import os, time

def _f(name, default):
    try:
        return float(os.environ.get(name, default))
    except ValueError:
        return float(default)

def timers():
    # (1.6.5) switch_after: the standby takes over only after the active unit was silent this long (20 minutes),
    # so a short network hiccup never moves the lead
    return {"beat": _f("UNIT_BEAT_EVERY", 5), "self_stop": _f("UNIT_SELF_STOP", 45),
            "switch_after": _f("UNIT_SWITCH_AFTER", 1200), "copy_again": _f("UNIT_COPY_AGAIN", 60),
            "handback": os.environ.get("UNIT_HANDBACK", "auto"), "handback_hold": _f("UNIT_HANDBACK_HOLD", 600),
            "other_gone": _f("UNIT_OTHER_GONE", OTHER_GONE), "copy_spacing": _f("UNIT_COPY_SPACING", COPY_SPACING)}

COPY_SPACING = 300                            # default (UNIT_COPY_SPACING sets it): s between two copy pairs for "the other unit is back", whatever the number of hubs; a return inside this time is copied once it has passed
OTHER_GONE = 60                                   # default (UNIT_OTHER_GONE sets it): s of silence after which hearing the other unit again is a return (shorter gaps are a slow beat round)


def other(seat):
    return "standby" if seat == "primary" else "primary"


class Pair:
    """One unit's view of the other one through one hub. svc: what all hubs of this unit share (contracts/around.md)."""
    def __init__(self, svc, seat="primary"):
        self.svc, self.seat = svc, seat
        self.t = timers()
        self.other_last = None                           # when a hub last heard the other unit (this unit's clock)

    def copy_twice(self, why):
        self.svc.copy_twice(why, self.t["copy_again"])

    def watch_other(self, res):
        """(1.6.5) when the other unit comes back (the hub hears it again after more than other_gone seconds of
        silence, see timers()), the notes are copied at once, and once more a minute later (by then it has sent what it
        wrote while away). The gap is read from when the hub last heard it, so a quick restart is seen too."""
        seen = (res.get("far") or {}).get("seen_ago")
        if not isinstance(seen, (int, float)) or isinstance(seen, bool):
            return
        last = time.monotonic() - seen
        if self.other_last is not None and last - self.other_last > self.t["other_gone"]:
            self.svc.copy_due = True                  # (1.17.0) a return inside copy_spacing is kept, not dropped
        if getattr(self.svc, "copy_due", False) and \
                time.monotonic() - getattr(self.svc, "copy_done_at", -1e12) >= self.t["copy_spacing"]:
            self.svc.copy_done_at = time.monotonic()   # (1.15.2) one limit for all hubs, not one per hub
            self.svc.copy_due = False
            self.copy_twice("the %s unit is back" % other(self.seat))
        if self.other_last is None or last > self.other_last:
            self.other_last = last
