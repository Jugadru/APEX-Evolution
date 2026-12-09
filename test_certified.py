import unittest
from fractions import Fraction as F
import numpy as np
from certified.oracle import expneg,jump,study
from certified.thb import hierarchy
from robust.thb import tensor
from discovery.fit import grid
from certified.selection import calibrate,evaluate
class CertifiedTests(unittest.TestCase):
    def test_exp(self):
        for x in (F(0),F(1,3),F(10),F(149),F(150)):
            a,b=expneg(x);self.assertLessEqual(a,b);self.assertGreaterEqual(a,0);self.assertLessEqual(b-a,F(1,10**40))
    def test_jump(self):
        p=[.7,.1,0,0,0,0,.2,.4,.5,.035,.04];a,b,e=jump(p,0,F(1,3),F(1,2));self.assertLessEqual(a,0);self.assertGreaterEqual(b,0);self.assertLess(max(abs(a),abs(b)),F(3,1000))
    def test_thb(self):
        b,C,L=hierarchy();u,v=grid(65,65);A=tensor(b,u,v)@C;self.assertLess(max(abs(A.sum(1)-1)),1e-12);self.assertGreaterEqual(A.min(),-1e-12);self.assertEqual(np.linalg.matrix_rank(A),C.shape[1]);self.assertEqual(max(L),2)
    def test_budget(self):
        c=calibrate(17);r=evaluate(23,c,3);self.assertEqual(c['k'],38);self.assertTrue(all(x['raw']<=768 for x in r['rows']));self.assertGreaterEqual(c['bound'],0)
if __name__=='__main__':unittest.main()
