import tempfile, unittest, sqlite3
from pathlib import Path
from evolution import *

def task(i,split='train',family='ellipsoid',version='v1',bias=1):
    d=(3+i,4,5);return Task(str(i),split,family,version,(d[0]+bias,d[1],d[2]),d)

class Test(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.path=Path(self.tmp.name)/'db.sqlite'; self.m=Memory(self.path)
    def tearDown(self): self.m.close();self.tmp.cleanup()
    def train(self,bias=1):
        for i in range(3):self.m.record(task(i))
        for i in range(3,6):self.m.record(task(i,'validation',bias=bias))
    def test_persistence(self):
        self.train(); self.assertTrue(self.m.promote('ellipsoid','v1'));self.m.close();self.m=Memory(self.path);self.assertEqual(self.m.retrieve('ellipsoid','v1'),(-1,0,0))
    def test_reserved(self):
        for s in ('heldout','ood','test'):
            with self.assertRaises(ValueError):self.m.record(task(8,s))
    def test_duplicate(self):
        self.m.record(task(1)); t=task(1,'validation');t=Task('other',t.split,t.family,t.version,t.observed,t.target)
        with self.assertRaises(sqlite3.IntegrityError):self.m.record(t)
    def test_bad_lesson(self):
        self.train(-1);self.assertFalse(self.m.promote('ellipsoid','v1'));self.assertIsNone(self.m.retrieve('ellipsoid','v1'))
    def test_insufficient(self):self.assertFalse(self.m.promote('ellipsoid','v1'))
    def test_version_scope(self):
        self.train();self.m.promote('ellipsoid','v1');self.assertIsNone(self.m.retrieve('ellipsoid','v2'));self.assertIsNone(self.m.retrieve('box','v1'))
    def test_quarantine(self):
        self.train();self.m.promote('ellipsoid','v1');self.m.quarantine('ellipsoid','v1');self.assertIsNone(self.m.retrieve('ellipsoid','v1'));self.assertFalse(self.m.promote('ellipsoid','v1'))
    def test_transfer(self):
        self.train();self.m.promote('ellipsoid','v1');o=Orchestrator(self.m)
        for i in range(6,12):
            t=task(i,'heldout');self.assertFalse(o.run(t)['final']['pass']);self.assertTrue(o.run(t,True)['final']['pass']);self.assertEqual(o.run(t,True)['attempts'],1)
    def test_feedback(self):
        r=Orchestrator(self.m).run(task(7,'heldout'),feedback=True);self.assertTrue(r['final']['pass']);self.assertEqual(r['attempts'],2)
    def test_curriculum(self):self.assertEqual(Curriculum.next_family({'box':[0,0,1],'ellipsoid':[1,1]}),'box')
    def test_visual(self):self.assertLess(Vision.compare(Vision.render('ellipsoid',(3,4,5)),Vision.render('ellipsoid',(5,4,5))),1)
    def test_invalid(self):
        with self.assertRaises(ValueError):Mathematics.build('ellipsoid',(1,0,2))
if __name__=='__main__':unittest.main()
