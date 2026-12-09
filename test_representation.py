import unittest
import numpy as np
from representation.fit import rational,spline,noise
from representation.seam import tensor,jets,enclosure,study
from discovery.fit import grid
from fractions import Fraction as F
class RepresentationTests(unittest.TestCase):
    def test_positive_weights(self):
        u,v=grid(31,25)
        for k in range(3):
            A=rational(u,v,k);self.assertGreaterEqual(A.min(),0);self.assertLess(max(abs(A.sum(1)-1)),1e-12)
    def test_local_spline(self):
        u,v=grid(41,41);A=spline((0,.75,.25,1)) (u,v);self.assertLess(max(abs(A.sum(1)-1)),1e-12)
    def test_physical_tensor(self):
        g,H=jets(0,.2,.14);a,n=tensor(g,H,np.eye(2),np.zeros((2,2,2)));T=np.array([[1.4,0],[.3,1.2]]);K=np.ones((2,2,2))*.2;b,m=tensor(g,H,T,K);self.assertLess(np.linalg.norm(a-b),1e-12)
    def test_nonpolynomial_intervals(self):
        I=enclosure(.14,F(1,5));self.assertTrue(all(l<=h and h-l<F(1,10**35) for l,h in I))
    def test_negative_control(self):
        r,_=study(17);self.assertTrue(all(x['metrics']['adaptive']['tensor_jump']<.003 and x['metrics']['negative']['negative_direction_lower']>.003 for x in r))
    def test_noise_budget(self):
        r=noise(17);self.assertTrue(all(x['readings']==768 for x in r['rows']));self.assertGreater(r['ambiguity_delta'],2*r['gate'])
if __name__=='__main__':unittest.main()
