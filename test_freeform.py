import unittest
import numpy as np
from freeform.oracle import certificate,sampled_jumps,weights
from freeform.learn import select
from freeform.bench import cases,observe,audit,shape
class FreeformTests(unittest.TestCase):
    def test_rational_certificate(self):
        r=certificate();self.assertGreater(r['lower'],4.54);self.assertEqual(r['max_change'],3.6)
    def test_smooth_controls(self):
        for f in (lambda u,v:np.sin(4*np.pi*u)+v*v,lambda u,v:np.maximum(u-1/3,0)**3+v*v):
            self.assertLess(max(sampled_jumps(f)),.003)
    def test_discontinuity_controls(self):
        for i in (0,1,2):
            f=lambda u,v:np.where(u>1/3,.02*(u-1/3)**i,0)+v*v
            self.assertGreater(sampled_jumps(f)[i],.003)
    def test_gaussian_regression(self):
        t=cases(None)[2];b,_=select(*observe(t));q=audit(t,shape(t,b[1]),b[1]);self.assertTrue(q['pass_math']);self.assertTrue(q['pass_native'])
    def test_new_adapter(self):
        t=cases(17)[0];f=lambda u,v:np.array([__import__('freeform.bench',fromlist=['truth']).truth(t,a,b) for a,b in zip(u,v)]);self.assertTrue(audit(t,shape(t,f),f)['pass_native'])
    def test_no_fresh_training(self):self.assertTrue(all(t['split']=='fresh' for t in cases(17)))
    def test_corruption(self):
        t=cases(None)[2];b,_=select(*observe(t));m=shape(t,b[1]);m['faces'].pop();self.assertFalse(audit(t,m,b[1])['pass_native'])
if __name__=='__main__':unittest.main()
