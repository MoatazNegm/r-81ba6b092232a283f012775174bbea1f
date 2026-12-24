import unittest
import rig, sim

class Watch(unittest.TestCase):
    """These pass before and after the change."""
    def test_default_short_silence(self):
        self.assertEqual(sim.run({}, [(100, 150)], 400), [])

    def test_default_return(self):
        self.assertEqual(sim.run({}, [(100, 200)], 600), [200])

    def test_default_second_return_waits(self):
        self.assertEqual(sim.run({}, [(100, 200), (250, 350)], 900), [200, 500])

    def test_two_hubs_never_closer_than_the_spacing(self):
        self.assertEqual(sim.run({}, [(100, 200)], 600, hubs=2), [200, 500])

    def test_rig_no_silence(self):
        self.assertEqual(sim.run(rig.MENV, [], 120), [])

class Times(unittest.TestCase):
    """The two settable times. The beat is 5 s unless the rig's settings say otherwise."""
    def test_other_gone_alone(self):
        env = {"UNIT_OTHER_GONE": "10"}
        self.assertEqual(sim.run(env, [(100, 110)], 250), [110])
        self.assertEqual(sim.run({}, [(100, 110)], 250), [])

    def test_other_gone_needs_a_longer_silence(self):
        self.assertEqual(sim.run({"UNIT_OTHER_GONE": "15"}, [(100, 110)], 250), [])

    def test_copy_spacing_alone(self):
        env = {"UNIT_COPY_SPACING": "20"}
        self.assertEqual(sim.run(env, [(100, 200), (250, 350)], 900), [200, 350])

    def test_copy_spacing_at_least(self):
        silences = [(100, 200), (250, 350)]
        self.assertEqual(sim.run({"UNIT_COPY_SPACING": "150"}, silences, 900), [200, 350])
        self.assertEqual(sim.run({"UNIT_COPY_SPACING": "155"}, silences, 900), [200, 355])

    def test_defaults(self):
        self.assertEqual(sim.run({}, [(100, 155)], 400), [])
        self.assertEqual(sim.run({}, [(100, 160)], 400), [160])
        self.assertEqual(sim.run({}, [(100, 200), (250, 350)], 900), [200, 500])

    def test_not_a_number_uses_the_default(self):
        env = {"UNIT_OTHER_GONE": "soon", "UNIT_COPY_SPACING": ""}
        self.assertEqual(sim.run(env, [(100, 155)], 400), [])
        self.assertEqual(sim.run(env, [(100, 200), (250, 350)], 900), [200, 500])

    def test_rig_copies_after_the_return(self):
        copies = sim.run(rig.MENV, [(60, 74), (90, 96)], 200)
        self.assertTrue([c for c in copies if 96 <= c <= 136], copies)

if __name__ == "__main__":
    unittest.main()
