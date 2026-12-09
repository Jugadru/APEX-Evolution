import unittest
import numpy as np
from fractions import Fraction as F
from information.fit import ridge,choose_sites,spline_study,noisy_task
from information.xyz import source,rounding_cell,interval_audit
class InformationTests(unittest.TestCase):
    def test_ridge(self):
        A=np.array([[1.,0,0],[1,1,0],[1,2,0]]);c=ridge(A,np.array([1.,2,3]),0.);self.assertLess(max(abs(A@c-[1,2,3])),1e-12)
    def test_no_pool_truth(self):
        A=np.eye(3);p=np.arange(30.).reshape(10,3);ids=choose_sites(A,p,A,np.ones(3),4,'hybrid');self.assertEqual(len(set(ids)),4)
    def test_spline_budget(self):
        rows=spline_study(15);self.assertTrue(all(r['initial_rank']==72 and all(x['readings']==246 for x in r['policies'].values()) for r in rows))
    def test_anchor_budget(self):
        r=noisy_task(np.random.default_rng(14));self.assertEqual(r['readings'],768);self.assertLess(abs(r['offset']-.001),.001)
    def test_rounding(self):
        l,r=rounding_cell(1.);self.assertEqual(l,F(1)-F(1,2**25));self.assertEqual(r,F(1)+F(1,2**24))
    def test_xyz_controls(self):
        r,m=source(19);c=r[0]['coeff'];p=np.asarray(m['xyz-0-adaptive']['vertices'],dtype=np.float32).astype(float);q=interval_audit(p,c,4);self.assertTrue(q['contained']);self.assertTrue(q['pass_bound']);n=np.asarray(m['xyz-0-negative']['vertices'],dtype=np.float32).astype(float);self.assertTrue(interval_audit(n,c,4,True)['detected_jump'])
if __name__=='__main__':unittest.main()
