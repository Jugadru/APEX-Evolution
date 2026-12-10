import unittest
import numpy as np
from continuous.study import variable_projection,thb_discover,bias_study
from continuous.tess import certify_vertices
from spectral.metric import mesh
class ContinuousTests(unittest.TestCase):
    def test_continuous(self):
        r=np.random.default_rng(17);u,v=r.random((2,150));x,y=r.random((2,96));f=lambda u,v:.7+.04*np.sin(2*np.pi*7.37*u)*np.cos(2*np.pi*5.21*v);(e,k,g,s),n=variable_projection((u,v,f(u,v)),(x,y,f(x,y)));self.assertLess(e,1e-8)
    def test_exact_bound(self):
        a=.13;m=mesh(a,0,0,33,17,'uniform');p=np.asarray(m['vertices'],dtype=np.float32).astype(float);r=certify_vertices(p,33,17,a);self.assertLess(r['vertex_bound'],1e-6);self.assertGreater(r['total'],r['vertex_bound']);p[10,2]+=.01;r=certify_vertices(p.astype(np.float32).astype(float),33,17,a);self.assertGreater(r['vertex_bound'],.009)
    def test_thb_budget(self):self.assertTrue(all(r['readings']==246 for r in thb_discover(13)))
    def test_bias_budget(self):self.assertTrue(all(r['readings']==768 for r in bias_study(13)))
