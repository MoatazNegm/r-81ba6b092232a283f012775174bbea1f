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

if __name__ == "__main__":
    unittest.main()
