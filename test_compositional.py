import unittest
from fractions import Fraction as F
import numpy as np
from compositional.fit import feature,fit,acquire
from compositional.certificate import mesh,certify,rays
from compositional.bias import study
class CompositionTests(unittest.TestCase):
    def test_support(self):
        self.assertEqual(feature(np.array([0.,.5,1.]),np.array([.5]*3),(.5,.5,.25,.25),'compact').tolist(),[0.,1.,0.])
    def test_fit(self):
        f=lambda u,v:.7+.05*feature(u,v,(.33,.44,.12,.13),'compact');o,w=acquire(f,17,True);r,_=fit(o,w);self.assertEqual(len(o[0])+len(w[0]),246);self.assertLess(r[0]['validation'],5e-5)
    def test_cert(self):
        terms=[('compact',(F(1,2),F(1,2),F(1,4),F(1,4)),F(1,1000))];m=mesh(terms,33);m['vertices']=np.asarray(m['vertices'],dtype=np.float32).astype(float).tolist();m['triangles']=2*len(m['faces']);r=certify(m,terms,33);self.assertTrue(r['position_pass']);self.assertTrue(r['angular_pass']);m['vertices'][500][2]+=.002;self.assertTrue(certify(m,terms,33)['vertex_violation'])
    def test_rays(self):
        r=rays(17);self.assertEqual([len(x['intervals']) for x in r],[4,2,0]*8)
    def test_bias(self):self.assertTrue(all(x['readings']==768 for x in study(17)))
