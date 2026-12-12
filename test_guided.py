import unittest
from fractions import Fraction as F
import numpy as np
from guided.study import atom,truth,identifiability
from guided.certify import envelope,tangent
class GuidedTests(unittest.TestCase):
    def test_gradient(self):
        u=np.array([.43,.51,.62]);v=np.array([.42,.53,.54]);q=(.5,.5,.2,.25);h=1e-6
        for k in (0,3,5,7,9):
            d=(atom(u+h,v,np.zeros(3,int),q,k)-atom(u-h,v,np.zeros(3,int),q,k))/(2*h);self.assertLess(max(abs(d-atom(u,v,np.ones(3,int),q,k))),1e-7)
    def test_linear_envelope(self):
        self.assertTrue(envelope([(0,0)],[0],[(1,2)],0,n=2)['passed'])
    def test_tangent(self):
        r=tangent(17);self.assertEqual(sum(x['exact_tangent'] is not None for x in r),4);self.assertTrue(all(not x['roots'] and not x['unknown'] for x in r if x['label']=='miss'))
    def test_duplicate(self):
        r=dict(kinds=[3,3],params=[[.5,.5,.2,.2]]*2,coeff=[.7,0,0,0,0,0,.1,.1]);u,v=np.random.default_rng(1).random((2,100));q=identifiability(r,u,v,np.zeros(100,int));self.assertLess(q['rank'],q['columns'])
