import unittest
from fractions import Fraction as F
import numpy as np
from structural.study import phi,param_bound
from structural.differential import stencil,isolate
from structural.noise import study
class StructuralTests(unittest.TestCase):
    def test_support(self):
        for p in (3,5,7,9):self.assertEqual(phi(np.array([0.,.5,1.]),np.array([.5]*3),(.5,.5,.25,.25),p).tolist(),[0.,1.,0.])
    def test_bound(self):
        r=dict(kinds=[5],params=[[.5,.5,.2,.2]],coeff=[.7,0,0,0,0,0,.04]);self.assertEqual(param_bound(r,[(5,[.5,.5,.2,.2],.04)]),0)
    def test_stencil(self):
        self.assertTrue(all(stencil(p,F(1,1000),7)['bound_valid'] for p in (3,5,7,9)))
    def test_miss(self):
        r=isolate([(1,F(1,2),F(1,8))],-F(101,100));self.assertEqual(r['roots']+r['unknown'],[])
    def test_noise(self):self.assertTrue(all(r['readings']==768 for r in study(17)))
