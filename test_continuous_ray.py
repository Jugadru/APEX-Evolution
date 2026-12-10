import unittest
from fractions import Fraction as F
from continuous.ray_exact import triangle,first,slab
class RayExactTests(unittest.TestCase):
    def test_hit(self):
        p=[(F(0),F(0),F(0)),(F(1),F(0),F(0)),(F(0),F(1),F(0))];t,co=triangle((F(1,4),F(1,4),F(2)),(F(0),F(0),F(-1)),p);self.assertEqual(t,2);self.assertFalse(co)
    def test_lattice_first(self):
        n={'vertices':[[0.,0.,0.],[0.,1.,0.],[1.,0.,0.],[1.,1.,0.]]}
        for diag in ('0','1'):
            t,k,c=first(n,diag,[.5,.5,2.],[0.,0.,-1.],2);self.assertEqual(t,2);self.assertFalse(c);self.assertEqual(k,2)
        t,k,c=first(n,'0',[2.,.5,2.],[0.,0.,-1.],2);self.assertIsNone(t)
