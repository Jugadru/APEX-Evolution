import tempfile, unittest, math
from pathlib import Path
import numpy as np
from discovery.fit import *
from discovery.fixtures import fixtures, observations
from discovery.audit import audit, mesh, c2
from discovery.run import Memory
from academy.verify import continuity

class DiscoveryTests(unittest.TestCase):
    def test_split(self):
        t=fixtures();self.assertEqual(len(t),22);self.assertEqual(len({x['id'] for x in t}),22)
    def test_legacy_impossible(self):
        for t in fixtures()[:2]:
            ref=continuity(mesh(t));bound=2*20*P['height']*30**2
            self.assertGreater(ref[2]-bound,P['continuity'])
    def test_legacy_harmonic(self):
        for t in fixtures()[:2]:
            m,tr=discover(*observations(t));q=audit(t,mesh(t,m),m);self.assertTrue(q['pass_geometry']);self.assertFalse(q['legacy_pass']);self.assertEqual(m['spec'][0],('harmonic',2))
    def test_bivariate(self):
        for family in ('polynomial','local-knot','transverse-wave'):
            t=next(t for t in fixtures() if t['family']==family and t['split']=='heldout');obs,val=observations(t);m,tr=discover(obs,val);self.assertTrue(audit(t,mesh(t,m),m)['pass_geometry']);self.assertFalse(audit(t,mesh(t,fit((('poly',3),('poly',3)),obs)),None)['pass_geometry'])
    def test_ood_abstention(self):
        for t in fixtures()[-2:]:
            m,_=discover(*observations(t));self.assertFalse(audit(t,mesh(t,m),m)['pass_geometry'])
    def test_memory(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'memory.sqlite';m=Memory(path)
            for t in fixtures():
                if t['family']=='polynomial' and t['split'] in ('train','validation'):
                    model,_=discover(*observations(t));m.record(t,model,audit(t,mesh(t,model),model)['pass_geometry'])
            self.assertTrue(m.promote('polynomial'));m.close();m=Memory(path);prior=m.retrieve('polynomial');self.assertIsNotNone(prior);self.assertIsNone(m.retrieve('polynomial','bad'));t=next(t for t in fixtures() if t['family']=='polynomial' and t['split']=='heldout');model,tr=discover(*observations(t),prior);self.assertEqual(len(tr),1);self.assertTrue(audit(t,mesh(t,model),model)['pass_geometry']);m.quarantine('polynomial');self.assertIsNone(m.retrieve('polynomial'));self.assertFalse(m.promote('polynomial'));m.close()
    def test_reserved(self):
        with tempfile.TemporaryDirectory() as tmp:
            m=Memory(Path(tmp)/'m.sqlite');t=fixtures()[0]
            for case in (t,dict(t,split='train')):
                with self.assertRaises(ValueError):m.record(case,{},True)
            self.assertFalse(m.promote('polynomial'));m.close()
    def test_topology_corruption(self):
        t=fixtures()[0];m,_=discover(*observations(t));shape=mesh(t,m);shape['faces'].pop();self.assertFalse(audit(t,shape,m)['pass_geometry'])
    def test_rank(self):
        x=np.zeros(20)
        with self.assertRaises(ValueError):fit((('poly',3),('poly',3)),(x,x,x))
    def test_regularization(self):
        t=fixtures()[2];obs,val=observations(t);spec=(('poly',5),('poly',3));a=fit(spec,obs,1e-6);self.assertTrue(np.isfinite(errors(a,val)))
if __name__=='__main__':unittest.main()
