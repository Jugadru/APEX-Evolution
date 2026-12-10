import unittest
from fractions import Fraction as F
import numpy as np
from spectral.study import spectral,block,thb,differential
from spectral.metric import I,certify
from discovery.fit import grid
class SpectralTests(unittest.TestCase):
    def test_sparse(self):
        r=np.random.default_rng(15);u,v=r.random((2,150));x,y=grid(12,8,True);f=lambda u,v:.7+.03*block(u,v,7,5)[:,1];e,k,g=spectral((u,v,f(u,v)),(x,y,f(x,y)));self.assertLess(e,1e-10);self.assertIn((7,5),k)
    def test_alias(self):
        u=np.arange(13)/12;self.assertLess(max(abs(np.sin(10*np.pi*u)-np.sin(34*np.pi*u))),1e-12)
    def test_interval(self):
        a=I(F(2));b=a.sqrt();self.assertLessEqual(b.l*b.l,2);self.assertGreaterEqual(b.h*b.h,2)
    def test_tensor(self):
        r=certify(.13);self.assertTrue(r['pass_positive']);self.assertTrue(r['reject_negative'])
    def test_budget(self):self.assertTrue(all(x['readings']==768 for x in differential(2)))
    def test_thb_budget(self):self.assertTrue(all(x['readings']==246 for x in thb(17)))
