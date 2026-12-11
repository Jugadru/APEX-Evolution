import unittest
from fractions import Fraction as F
import numpy as np
from multiscale.study import fit_models,radial,hidden,bias
from multiscale.certify import roots,differential,grazing
from adaptive.revision import generate
from discovery.fit import grid
class MultiscaleTests(unittest.TestCase):
    def test_local_radial(self):
        rng=np.random.default_rng(17);u,v=rng.random((2,198));x,y=rng.random((2,48));f=lambda u,v:.7+.13*radial(u,v,(.41,.59,.12,.15))
        r,_=fit_models((u,v,f(u,v)),(x,y,f(x,y)));self.assertLess(r[2],1e-8)
    def test_hidden_budget(self):
        self.assertTrue(all(r['readings']==246 for r in hidden(19)))
    def test_bias_budget(self):
        self.assertTrue(all(r['readings']==768 for r in bias(19)))
    def test_tangent(self):
        self.assertEqual(roots(1,-1,F(1,4))['kind'],'tangent')
        self.assertEqual(roots(1,-1,F(1,4)+F(1,10**15))['kind'],'miss')
        self.assertEqual(roots(1,-1,F(1,4)-F(1,10**15))['kind'],'two')
    def test_grazing(self):
        self.assertTrue(all(r['kind']=={'hit':'two','tangent':'tangent','miss':'miss'}[r['control']] for r in grazing(17)))
    def test_dual(self):
        a=.13;n,(u,v)=generate(a);n['vertices']=np.asarray(n['vertices'],dtype=np.float32).astype(float).tolist();n['triangles']=2*len(n['faces']);r=differential(n,u,v,a);self.assertTrue(r['dual_pass']);self.assertTrue(r['negative_seam_reject']);self.assertLess(n['triangles'],262144)
