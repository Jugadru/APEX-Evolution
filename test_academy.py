import copy, tempfile, unittest
from pathlib import Path
from academy.geometry import *
from academy.verify import qa,continuity
from academy.evaluate import SkillLibrary,choose,iou

def evidence(ok):
    return {'pass':ok,'pass_geometry':ok,'continuity':[0,0,0],'views':{'side':1,'front':1,'oblique':1}}
class AcademyTests(unittest.TestCase):
    def test_partition(self):
        ts=tasks();self.assertEqual(len(ts),16);self.assertEqual(len({tuple(t['coeff']) for t in ts}),16)
    def test_basis(self):
        for m in METHODS:
            for i in range(101):
                b=basis(m,i/100);self.assertAlmostEqual(sum(b),1);self.assertTrue(all(x>=0 for x in b))
    def test_global(self):
        for t in tasks():
            if t['family']=='global':
                for m in METHODS:self.assertTrue(qa(t,mesh(t,m))['pass_geometry'])
    def test_local(self):
        for t in tasks():
            if t['family']=='local':
                self.assertFalse(qa(t,mesh(t,'bezier'))['pass_geometry']);self.assertTrue(qa(t,mesh(t,'bspline'))['pass_geometry'])
    def test_continuity(self):
        for t in tasks():
            for m in METHODS:self.assertLess(max(continuity(mesh(t,m))),1e-8)
    def test_discontinuity(self):
        m=mesh(tasks()[0],'bezier');n=P['grid_v']+1
        for i in range(11,15):
            for j in range(n):
                a,b,c=m['vertices'][i*n+j];m['vertices'][i*n+j]=(a,b,c+.02)
        self.assertGreater(continuity(m)[0],.01)
    def test_invalid_mesh(self):
        t=tasks()[0];m=mesh(t,'bezier');m['faces'].pop();self.assertFalse(qa(t,m)['pass_geometry'])
        m=mesh(t,'bezier');m['faces'][0]=(0,1,2,999999);self.assertFalse(qa(t,m)['pass_geometry'])
    def test_bottom(self):
        t=tasks()[0];m=mesh(t,'bezier');a,b,c=m['vertices'][-1];m['vertices'][-1]=(a,b,.1);self.assertFalse(qa(t,m)['pass_geometry'])
    def test_ood(self):
        for t in tasks():
            if t['family']=='ood':
                for m in METHODS:self.assertFalse(qa(t,mesh(t,m))['pass_geometry'])
    def test_memory(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'m.sqlite';lib=SkillLibrary(path)
            for t in tasks():
                if t['family']=='local' and t['split'] in ('train','validation'):
                    lib.record(t,'bezier',evidence(False));lib.record(t,'bspline',evidence(True))
            self.assertTrue(lib.promote('local'));lib.close();lib=SkillLibrary(path);self.assertEqual(lib.retrieve('local'),'bspline');self.assertIsNone(lib.retrieve('local','wrong'));self.assertIsNone(lib.retrieve('ood'));lib.quarantine('local');self.assertFalse(lib.promote('local'));self.assertIsNone(lib.retrieve('local'));lib.close()
    def test_leakage(self):
        with tempfile.TemporaryDirectory() as tmp:
            lib=SkillLibrary(Path(tmp)/'m.sqlite');t=next(t for t in tasks() if t['split']=='heldout')
            for x in (t,dict(t,split='train')):
                with self.assertRaises(ValueError):lib.record(x,'bspline',evidence(True))
            t=tasks()[0];r=evidence(True);r['pass_geometry']=False
            with self.assertRaises(ValueError):lib.record(t,'bezier',r)
            self.assertFalse(lib.promote('global'));lib.close()
    def test_visual_iou(self):self.assertEqual(iou({1,2},{2,3}),1/3)
if __name__=='__main__':unittest.main()
