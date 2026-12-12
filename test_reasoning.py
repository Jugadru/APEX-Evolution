import unittest
from fractions import Fraction as F
from reasoning.certificate import cover,finite_bank,tangencies
from reasoning.noise import study
class ReasoningTests(unittest.TestCase):
    def test_flat_bound(self):self.assertTrue(cover([(0,0)],0,4)['passed'])
    def test_subdivision(self):
        p=[(F(i,5),F(j,5)) for i in range(6) for j in range(6)];self.assertLessEqual(cover(p,F(1,1000),7)['upper'],cover(p,F(1,1000),4)['upper'])
    def test_bank(self):self.assertTrue(all(r['remaining']>=1 and r['readings']==18 for r in finite_bank(17)))
    def test_tangent(self):
        r=tangencies(17);self.assertTrue(all(x['exact_double'] and len(x['two']['roots'])==2 and not x['miss']['roots'] and not x['miss']['unknown'] for x in r))
    def test_noise(self):self.assertTrue(all(r['readings']==768 for r in study(17)))
