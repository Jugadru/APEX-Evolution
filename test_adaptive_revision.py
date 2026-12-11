import unittest
from fractions import Fraction as F
import numpy as np
from adaptive.revision import generate
from adaptive.tess import certify
from adaptive.coverage import study
from continuous.ray_exact import triangle
class AdaptiveRevisionTests(unittest.TestCase):
    def test_dual(self):
        n,(u,v)=generate(.13);n['vertices']=np.asarray(n['vertices'],dtype=np.float32).astype(float).tolist();n['triangles']=2*len(n['faces']);c=certify(n,u,v,.13);self.assertTrue(c['passed']);self.assertLessEqual(c['prior_global_bound'],.0001);self.assertLess(n['triangles'],262144)
    def test_coplanar(self):
        p=[(F(0),F(0),F(0)),(F(1),F(0),F(0)),(F(0),F(1),F(0))];t,co=triangle((F(0),F(1,4),F(0)),(F(1),F(0),F(0)),p);self.assertIsNone(t);self.assertTrue(co)
    def test_coverage(self):
        r=study(19);self.assertEqual(len(r['sites']),33);self.assertTrue(r['witness']['exact_no_support']);self.assertTrue(all(x['readings']==246 for x in r['rows']))
