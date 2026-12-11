import unittest
from fractions import Fraction as F
import numpy as np
from adaptive.tess import generate,certify,strip
from adaptive.study import hidden,bias,region
class AdaptiveTests(unittest.TestCase):
    def test_strip(self):self.assertGreater(strip(-.1,.1,.13,0),0)
    def test_mesh(self):
        n,(u,v)=generate(.13,F(1,100000));n['vertices']=np.asarray(n['vertices'],dtype=np.float32).astype(float).tolist();n['triangles']=2*len(n['faces']);r=certify(n,u,v,.13);self.assertTrue(r['passed']);self.assertLess(n['triangles'],262144)
    def test_hidden(self):self.assertTrue(all(r['readings']==246 and r['initial']==0 for r in hidden(17)['rows']))
    def test_bias(self):self.assertTrue(all(r['readings']==768 for r in bias(17)))
    def test_region(self):self.assertTrue(all(r['readings']==246 for r in region(17,True)))
