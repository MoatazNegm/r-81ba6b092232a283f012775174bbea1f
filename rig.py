"""Settings of the test rig: two units and a hub on one machine, with short timers."""
import os
W = os.environ.get("RIG_DIR", "/tmp/rig")
LAB = dict(UNIT_AUTO_UPDATE="0", UNIT_BEAT_EVERY="1", UNIT_SWITCH_AFTER="8", UNIT_SWITCH_GAP="10",
           UNIT_SELF_STOP="6", UNIT_HANDBACK_HOLD="15")
ENV = dict(os.environ, **LAB, UNIT_COPY_STORE=W + "/store")
# the units wait longer than the hub's own changeover time, and see a return and copy again after short times
MENV = dict(ENV, UNIT_SWITCH_AFTER="20", UNIT_COPY_AGAIN="5", UNIT_OTHER_GONE="3", UNIT_COPY_SPACING="5")
