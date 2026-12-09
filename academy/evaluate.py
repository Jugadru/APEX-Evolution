"""Offline policy ablation from actual Blender renders, not a wall-time speedup claim."""
import json,sqlite3,sys,statistics,hashlib
from pathlib import Path
from academy.geometry import P,tasks,METHODS
from academy.verify import qa,continuity

class SkillLibrary:
    def __init__(self,path):
        self.db=sqlite3.connect(path)
        self.db.executescript('CREATE TABLE IF NOT EXISTS episode(id TEXT,method TEXT,split TEXT CHECK(split IN (\'train\',\'validation\')),payload TEXT,PRIMARY KEY(id,method)); CREATE TABLE IF NOT EXISTS skill(family TEXT,version TEXT,method TEXT,evidence TEXT,status TEXT,PRIMARY KEY(family,version));')
    def record(self,t,method,result):
        if t['split'] not in ('train','validation') or t not in tasks() or method not in METHODS: raise ValueError('reserved or unknown task')
        expected=result['pass_geometry'] and max(result['continuity'])<=P['continuity_tolerance'] and min(result['views'].values())>=P['silhouette_iou']
        if result['pass']!=expected: raise ValueError('inconsistent evidence')
        with self.db:self.db.execute('INSERT INTO episode VALUES(?,?,?,?)',(t['id'],method,t['split'],json.dumps(result,allow_nan=False)))
    def promote(self,family):
        ts=tasks()
        if self.db.execute("SELECT 1 FROM skill WHERE family=? AND version=? AND status='quarantined'",(family,P['version'])).fetchone():return False
        evidence=[]
        for split in ('train','validation'):
            group=[t for t in ts if t['family']==family and t['split']==split]
            if len(group)<2:return False
            for t in group:
                rows=dict(self.db.execute('SELECT method,payload FROM episode WHERE id=? AND split=?',(t['id'],split)))
                if set(rows)!=set(METHODS):return False
                a,b=(json.loads(rows[m]) for m in METHODS)
                if not b['pass']:return False
                evidence.append(dict(id=t['id'],split=split,baseline=a['pass'],candidate=b['pass']))
        if all(e['baseline'] for e in evidence if e['split']=='validation'):return False
        with self.db:self.db.execute('INSERT OR REPLACE INTO skill VALUES(?,?,?,?,?)',(family,P['version'],'bspline',json.dumps(evidence),'active'))
        return True
    def retrieve(self,family,version=P['version']):
        r=self.db.execute("SELECT method FROM skill WHERE family=? AND version=? AND status='active'",(family,version)).fetchone();return r[0] if r else None
    def quarantine(self,family):
        with self.db:self.db.execute("UPDATE skill SET status='quarantined' WHERE family=? AND version=?",(family,P['version']))
    def close(self):self.db.close()

def mask(path):
    from PIL import Image
    with Image.open(path) as im:
        return {i for i,a in enumerate(im.convert('RGBA').getchannel('A').tobytes()) if a>=128}
def iou(a,b):return len(a&b)/len(a|b) if a|b else 0.
def measure(root,t,method,m):
    key=t['id']+'-';q=qa(t,m);c=continuity(m) if q['manifold'] else [1e9]*3;vs={v:iou(mask(root/(key+method+'-'+v+'.png')),mask(root/(key+'reference-'+v+'.png'))) for v in P['feedback_views']+[P['reserved_view']]}
    ok=q['pass_geometry'] and max(c)<=P['continuity_tolerance'] and min(vs.values())>=P['silhouette_iou']
    return dict(**q,continuity=c,views=vs,pass_=ok)|{'pass':ok}
def choose(t,rows,mode,lib):
    base=lib.retrieve(t['family']) if 'memory' in mode else None; first=base or 'bezier'; selected=first; tries=1
    if 'visual' in mode:
        # Select only on feedback views; never inspect oblique view during selection.
        score=lambda m:statistics.mean(rows[m]['views'][v] for v in P['feedback_views'])
        other=next(m for m in METHODS if m!=first);tries+=1
        if score(other)>score(first):selected=other
    if 'qa' in mode and not (rows[selected]['pass_geometry'] and max(rows[selected]['continuity'])<=P['continuity_tolerance']):
        other=next(m for m in METHODS if m!=selected)
        if 'visual' not in mode:tries+=1
        if rows[other]['pass_geometry'] and max(rows[other]['continuity'])<=P['continuity_tolerance']:selected=other
    return dict(first=first,selected=selected,attempts=tries,result=rows[selected])
def run(root):
    if (root/'academy.sqlite').exists(): raise FileExistsError('use a fresh evidence directory; never overwrite memory')
    data=json.loads((root/'native_meshes.json').read_text());ts=tasks();lib=SkillLibrary(root/'academy.sqlite');records={}
    for t in ts:
        if t['split'] not in ('train','validation'):continue
        for method in METHODS:
            r=measure(root,t,method,data[t['id']+'-'+method]);lib.record(t,method,r);records[t['id']+'-'+method]=r
    promoted={f:lib.promote(f) for f in P['family']};lib.close();lib=SkillLibrary(root/'academy.sqlite');modes=('baseline','memory','visual','qa','memory+qa');results={}
    for t in ts:
        if t['split'] not in ('heldout','ood'):continue
        rows={m:measure(root,t,m,data[t['id']+'-'+m]) for m in METHODS};records.update({t['id']+'-'+m:r for m,r in rows.items()})
        for mode in modes:results.setdefault(t['split'],{}).setdefault(mode,[]).append(dict(id=t['id'],**choose(t,rows,mode,lib)))
    summary={s:{m:dict(n=len(rs),passed=sum(r['result']['pass'] for r in rs),attempts=sum(r['attempts'] for r in rs),mean_error=statistics.mean(r['result']['max_error'] for r in rs),mean_reserved_iou=statistics.mean(r['result']['views'][P['reserved_view']] for r in rs)) for m,rs in modes_.items()} for s,modes_ in results.items()}
    report=dict(protocol_sha256=hashlib.sha256(Path(__file__).with_name('protocol.json').read_bytes()).hexdigest(),runtime=json.loads((root/'runtime.json').read_text()),promoted=promoted,memory_rows=lib.db.execute('SELECT count(*) FROM episode').fetchone()[0],summary=summary,results=results,records=records);lib.close();return report
if __name__=='__main__':
    root=Path(sys.argv[1]);report=run(root);(root/'academy_report.json').write_text(json.dumps(report,indent=2,allow_nan=False));print(json.dumps({k:report[k] for k in ('runtime','promoted','memory_rows','summary')},indent=2))
