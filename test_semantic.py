import unittest
from fractions import Fraction as F
import numpy as np
from semantic.study import atom,reflection_metrics
from semantic.certificate import profile,cell,mesh,certify,occlusion
class SemanticTests(unittest.TestCase):
    def test_curve(self):
        x=np.linspace(0,1,11);q=[.5,.2,.1,.12];y=q[0]+q[1]*(x-.5)+q[2]*(x-.5)**2;self.assertTrue(np.allclose(atom(x,y,q,'ridge'),1))
    def test_reflection(self):
        f=lambda u,v:.7+.1*u;self.assertEqual(reflection_metrics(f,f,np.array([.2,.8]),np.array([.4,.6]))['reflection_0'],0)
    def test_compact(self):self.assertEqual(profile(F(1),5),0)
    def test_native_bound(self):
        x=[F(i,8) for i in range(9)];m=mesh((),x,x);m['vertices']=np.asarray(m['vertices'],dtype=np.float32).astype(float).tolist();m['triangles']=2*len(m['faces']);self.assertTrue(certify(m,(),x,x)['passed']);m['vertices'][20][2]+=.001;self.assertFalse(certify(m,(),x,x)['passed'])
    def test_occlusion(self):self.assertTrue(all(r['active_unique'] for r in occlusion(17)))
