import unittest
import numpy as np
from reasoning.narrow import acquire
class NarrowReasoningTests(unittest.TestCase):
    def test_budget(self):
        f=lambda u,v,ch:.7+np.zeros(len(u))
        for m in ('random','cover','probe'):
            p,z,v,w=acquire(f,17,m);self.assertEqual(len(z)+len(w),246);self.assertEqual(len(p),198);self.assertEqual(len(v),48)
