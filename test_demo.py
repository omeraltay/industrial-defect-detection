import unittest
from demo import detect, surface


class Inspection(unittest.TestCase):
    def test_localization(self):
        expected = {(x, y) for x in range(6, 9) for y in range(10, 14)}
        for level in (90, 160):
            for seed in range(10):
                self.assertEqual(detect(surface(seed, level, True)), expected)
                self.assertFalse(detect(surface(seed, level)))

    def test_shadow_is_a_false_positive(self):
        image = surface(0, 120)
        image[0] = [60] * 32
        self.assertEqual(len(detect(image)), 32)
