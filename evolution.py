"""E1: deterministic operational learning; no LLM or network dependency."""
import json, sqlite3, statistics, hashlib, math
from dataclasses import dataclass, asdict

@dataclass(frozen=True)
class Task:
    id: str
    split: str
    family: str
    version: str
    observed: tuple
    target: tuple
    def key(self):
        return hashlib.sha256(json.dumps([self.family,self.version,self.target]).encode()).hexdigest()

class Mathematics:
    @staticmethod
    def build(family, dims):
        if family not in ('ellipsoid','box') or len(dims)!=3 or not all(math.isfinite(x) and x>0 for x in dims):
            raise ValueError('unsupported geometry')
        return tuple(dims)

class Artist:
    def generate(self, task, delta=(0,0,0)):
        return Mathematics.build(task.family,tuple(a+b for a,b in zip(task.observed,delta)))

class Vision:
    @staticmethod
    def render(family,dims):
        # Orthographic binary mask, fixed calibrated grid; not aesthetic assessment.
        return {(x,y) for x in range(-20,21) for y in range(-20,21)
                if (x/dims[0])**2+(y/dims[2])**2<=1} if family=='ellipsoid' else {(x,y) for x in range(-20,21) for y in range(-20,21) if abs(x)<=dims[0] and abs(y)<=dims[2]}
    @staticmethod
    def compare(a,b):
        return len(a&b)/len(a|b)

class QA:
    @staticmethod
    def evaluate(task, model):
        # Independent analytic dimensional contract; not a general mesh oracle.
        errors=tuple(b-a for a,b in zip(model,task.target))
        return {'errors':errors,'pass':len(model)==3 and all(math.isfinite(e) and abs(e)<=1e-9 for e in errors)}

class Critic:
    @staticmethod
    def diagnose(report):
        return 'dimension' if not report['pass'] else 'none'

class Repair:
    @staticmethod
    def correct(model,report):
        return tuple(a+b for a,b in zip(model,report['errors']))

class Memory:
    def __init__(self,path):
        self.db=sqlite3.connect(path)
        self.db.executescript('CREATE TABLE IF NOT EXISTS episodes(id TEXT PRIMARY KEY, split TEXT CHECK(split IN (\'train\',\'validation\')), fingerprint TEXT UNIQUE, family TEXT, version TEXT, payload TEXT); CREATE TABLE IF NOT EXISTS skills(family TEXT, version TEXT, delta TEXT, evidence TEXT, status TEXT, PRIMARY KEY(family,version));')
    def close(self): self.db.close()
    def record(self,task):
        if task.split not in ('train','validation'): raise ValueError('reserved split')
        if not task.id or not task.version or len(task.observed)!=3 or len(task.target)!=3: raise ValueError('invalid task')
        Mathematics.build(task.family,task.observed); Mathematics.build(task.family,task.target)
        with self.db:
            self.db.execute('INSERT INTO episodes VALUES(?,?,?,?,?,?)',(task.id,task.split,task.key(),task.family,task.version,json.dumps(asdict(task))))
    def tasks(self,family,version,split):
        return [Task(**json.loads(r[0])) for r in self.db.execute('SELECT payload FROM episodes WHERE family=? AND version=? AND split=? ORDER BY id',(family,version,split))]
    def promote(self,family,version):
        if self.db.execute("SELECT 1 FROM skills WHERE family=? AND version=? AND status='quarantined'",(family,version)).fetchone(): return False
        train=self.tasks(family,version,'train'); val=self.tasks(family,version,'validation')
        if len(train)<3 or len(val)<3: return False
        delta=tuple(statistics.median(t.target[i]-t.observed[i] for t in train) for i in range(3))
        checks=[]
        for t in val:
            try: before=QA.evaluate(t,Artist().generate(t)); after=QA.evaluate(t,Artist().generate(t,delta))
            except ValueError: return False
            checks.append({'id':t.id,'before':before,'after':after})
        if not all(c['after']['pass'] for c in checks) or all(c['before']['pass'] for c in checks): return False
        with self.db:
            self.db.execute('INSERT OR REPLACE INTO skills VALUES(?,?,?,?,?)',(family,version,json.dumps(delta),json.dumps({'train':[t.id for t in train],'validation':checks}),'active'))
        return True
    def retrieve(self,family,version):
        row=self.db.execute("SELECT delta FROM skills WHERE family=? AND version=? AND status='active'",(family,version)).fetchone()
        return tuple(json.loads(row[0])) if row else None
    def quarantine(self,family,version):
        with self.db: self.db.execute("UPDATE skills SET status='quarantined' WHERE family=? AND version=?",(family,version))

class Curriculum:
    @staticmethod
    def next_family(results):
        if not results: return None
        return min(results,key=lambda k:(sum(results[k])/len(results[k]),k))

class Orchestrator:
    def __init__(self,memory): self.memory=memory
    def run(self,task,use_memory=False,feedback=False):
        delta=self.memory.retrieve(task.family,task.version) if use_memory else None
        model=Artist().generate(task,delta or (0,0,0)); first=QA.evaluate(task,model); attempts=1
        if feedback and Critic.diagnose(first)!='none':
            model=Mathematics.build(task.family,Repair.correct(model,first)); attempts+=1
        final=QA.evaluate(task,model)
        visual=Vision.compare(Vision.render(task.family,model),Vision.render(task.family,task.target))
        return {'first':first,'final':final,'attempts':attempts,'visual_iou':visual,'retrieved':delta is not None}
