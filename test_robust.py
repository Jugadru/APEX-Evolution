import unittest
import numpy as np
from freeform.learn import radial
from freeform.bench import cases,observe,truth
from robust.model import jac,derivatives,multistart,acquire
from robust.thb import basis,evaluate,study
from robust.xyz import truth as xyz_truth,design
from discovery.fit import grid
class RobustTests(unittest.TestCase):
    def test_parameter_jacobian(self):
        p=np.array([.7,.1,-.05,.04,.01,.02,.2,.4,.6,.12,.17]);u,v=grid(7,9);h=1e-6;eye=np.eye(len(p));fd=np.column_stack([(radial(p+h*e,u,v)-radial(p-h*e,u,v))/(2*h) for e in eye]);self.assertLess(np.max(abs(fd-jac(p,u,v))),1e-7)
    def test_analytic_spatial_derivatives(self):
        p=np.array([.7,.1,-.05,.04,.01,.02,.2,.4,.6,.12,.17]);u,v=grid(7,9,True);h=1e-4;f=lambda a,b:radial(p,a,b);z=f(u,v);fd=np.column_stack([(f(u+h,v)-f(u-h,v))/(2*h),(f(u,v+h)-f(u,v-h))/(2*h),(f(u+h,v)-2*z+f(u-h,v))/h**2,(f(u+h,v+h)-f(u+h,v-h)-f(u-h,v+h)+f(u-h,v-h))/(4*h*h),(f(u,v+h)-2*z+f(u,v-h))/h**2]);self.assertLess(np.max(abs(fd-derivatives(p,u,v))),1e-4)
    def test_thb_invariants(self):
        for box in ((.125,.875,.125,.875),(0,.75,0,.75)):
            b,C,meta=basis(box);u,v=grid(65,65);m=evaluate(b,C,u,v);self.assertGreater(meta['fine_active'],0);self.assertGreaterEqual(m.min(),-1e-12);self.assertLess(max(abs(m.sum(axis=1)-1)),1e-12);self.assertEqual(np.linalg.matrix_rank(m),C.shape[1]);self.assertLess(max(abs(evaluate(b,C,u,v,2,0).sum(axis=1))),1e-10)
    def test_thb_not_automatic_fit(self):self.assertTrue(all(x['thb']['dense_error']>1e-4 for x in study()['fits']))
    def test_multistart_known(self):
        t=cases(3149875982)[0];p,q=multistart(*observe(t));u,v=grid(121,65);self.assertLess(max(abs(radial(p,u,v)-np.array([truth(t,a,b) for a,b in zip(u,v)]))),1e-4);self.assertGreater(q['attempts'],1)
    def test_historical_narrow_acquisition(self):
        t=cases(3149875982)[-1];o,w=observe(t);p,q=acquire(lambda u,v:(u,v,np.array([truth(t,a,b) for a,b in zip(u,v)])),o,w);u,v=grid(121,65);self.assertLess(max(abs(radial(p,u,v)-np.array([truth(t,a,b) for a,b in zip(u,v)]))),1e-4);self.assertGreater(q['fit_sites'],117)
    def test_xyz_nonheight(self):
        t=[.4,.03,.65];u=np.array([1/6,.5]);v=np.array([.5,.5]);p=xyz_truth(t,u,v);self.assertLess(abs(p[0,0]-p[1,0]),1e-12);self.assertGreater(abs(p[0,2]-p[1,2]),.5);u,v=grid(13,9);c=np.linalg.lstsq(design(u,v,True),xyz_truth(t,u,v),rcond=None)[0];x,y=grid(41,35);self.assertLess(np.max(abs(design(x,y,True)@c-xyz_truth(t,x,y))),1e-12)
if __name__=='__main__':unittest.main()
