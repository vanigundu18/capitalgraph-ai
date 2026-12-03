import unittest
from engine import SAMPLE, forecast, can_release, Obligation
class Rules(unittest.TestCase):
    def test_forecast(self): self.assertEqual(sum(forecast(SAMPLE).values()),4400000000)
    def test_duplicate(self):
        with self.assertRaises(ValueError): forecast([SAMPLE[0],SAMPLE[0]])
    def test_gate(self):
        x=SAMPLE[0]
        self.assertFalse(can_release(x,set(),{x.id},x.cents))
        self.assertFalse(can_release(x,{x.milestone},set(),x.cents))
        self.assertFalse(can_release(x,{x.milestone},{x.id},x.cents-1))
        self.assertTrue(can_release(x,{x.milestone},{x.id},x.cents))
    def test_invalid(self):
        with self.assertRaises(ValueError): Obligation('x','v','s',-1,'2027-01-01','m','c')
