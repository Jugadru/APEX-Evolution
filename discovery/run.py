"""Prepare a frozen split registry, compare policies, persist scoped skills."""
import json,sqlite3,sys,time,hashlib
from pathlib import Path
import numpy as np
from discovery.fit import P,discover,fit,errors,grid
from discovery.fixtures import fixtures,observations
from discovery.audit import audit,mesh

def key(t):return hashlib.sha256(json.dumps(t,sort_keys=True).encode()).hexdigest()
class Memory:
    def __init__(self,path):
        self.db=sqlite3.connect(path);self.db.executescript("CREATE TABLE IF NOT EXISTS episodes(id TEXT PRIMARY KEY, fingerprint TEXT UNIQUE, family TEXT, split TEXT CHECK(split IN ('train','validation')), model TEXT, passed INTEGER); CREATE TABLE IF NOT EXISTS skills(family TEXT PRIMARY KEY, version TEXT, spec TEXT, evidence TEXT, status TEXT);")
    def record(self,t,m,passed):
        if t not in fixtures() or t['split'] not in ('train','validation'):raise ValueError('reserved or unknown task')
        with self.db:self.db.execute('INSERT INTO episodes VALUES(?,?,?,?,?,?)',(t['id'],key(t),t['family'],t['split'],json.dumps(m),int(passed)))
    def promote(self,family):
        if self.db.execute("SELECT 1 FROM skills WHERE family=? AND status='quarantined'",(family,)).fetchone():return False
        rows=self.db.execute('SELECT id,split,model,passed FROM episodes WHERE family=? ORDER BY id',(family,)).fetchall();expected={t['id'] for t in fixtures() if t['family']==family and t['split'] in ('train','validation')}
        if len(rows)!=4 or {r[0] for r in rows}!=expected or not all(r[3] for r in rows):return False
        specs={json.dumps(json.loads(r[2])['spec']) for r in rows}
        if len(specs)!=1:return False
        with self.db:self.db.execute('INSERT OR REPLACE INTO skills VALUES(?,?,?,?,?)',(family,P['version'],specs.pop(),json.dumps([r[0] for r in rows]),'active'))
        return True
    def retrieve(self,family,version=P['version']):
        r=self.db.execute("SELECT spec FROM skills WHERE family=? AND version=? AND status='active'",(family,version)).fetchone();return json.loads(r[0]) if r else None
    def quarantine(self,family):
        with self.db:self.db.execute("UPDATE skills SET status='quarantined' WHERE family=?",(family,))
    def close(self):self.db.close()

def prepare(root):
    root.mkdir(parents=True,exist_ok=True);db=root/'discovery.sqlite'
    if db.exists():raise FileExistsError(db)
    start=time.perf_counter();m=Memory(db);records=[];native={};ts=fixtures()
    def evaluate(t,prior=None):
        obs,val=observations(t);a=time.perf_counter();model,trace=discover(obs,val,prior);elapsed=time.perf_counter()-a;return model,trace,audit(t,mesh(t,model),model),elapsed
    for t in ts:
        if t['split'] in ('train','validation'):
            model,trace,q,elapsed=evaluate(t);m.record(t,model,q['pass_geometry']);records.append(dict(id=t['id'],split=t['split'],model=model,trace=trace,qa=q,wall=elapsed))
    promoted={f:m.promote(f) for f in ('polynomial','local-knot','transverse-wave')};m.close();m=Memory(db)
    for t in ts:
        if t['split'] in ('train','validation'):continue
        obs,val=observations(t);baseline=fit((('poly',3),('poly',3)),obs); row=dict(id=t['id'],split=t['split'],baseline=audit(t,mesh(t,baseline),baseline),policies={});native[t['id']+'-reference']=mesh(t);native[t['id']+'-baseline']=mesh(t,baseline)
        for policy in ('discovery','memory'):
            model,trace,q,elapsed=evaluate(t,m.retrieve(t['family']) if policy=='memory' else None);row['policies'][policy]=dict(model=model,trace=trace,qa=q,wall=elapsed)
            if policy=='memory':native[t['id']+'-adaptive']=mesh(t,model)
        records.append(row)
    # Controlled noisy-observation ablation; same clean validation, no reserved cases used.
    rng=np.random.default_rng(P['seed']+1);reg=[]
    for t in ts:
        if t['split']!='validation':continue
        obs,val=observations(t);spec=(('spline',(.25,.5,.75)),('spline',(.25,.5,.75)));noisy=(*obs[:2],obs[2]+rng.normal(0,.001,len(obs[2])))
        reg.append(dict(id=t['id'],errors=[dict(lam=lam,error=errors(fit(spec,noisy,lam),val)) for lam in P['ridge']]))
    report=dict(promoted=promoted,episodes=m.db.execute('SELECT count(*) FROM episodes').fetchone()[0],records=records,regularization=reg,wall=time.perf_counter()-start,protocol=P);m.close();(root/'math.json').write_text(json.dumps(report,indent=2));(root/'input_meshes.json').write_text(json.dumps(native));(root/'fixtures.json').write_text(json.dumps(ts,indent=2));return report
if __name__=='__main__':prepare(Path(sys.argv[1]))
