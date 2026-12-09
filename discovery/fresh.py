"""Fresh post-freeze transfer; readonly memory, no promotion or tuning."""
import json,sys,sqlite3,hashlib,time
from pathlib import Path
import numpy as np
from discovery.fit import P,fit,discover
from discovery.fixtures import observations
from discovery.audit import mesh,audit
from discovery.visual import compare,visual_pass
SEED=74209163

def tasks():
    r=np.random.default_rng(SEED)
    return [dict(id=f'fresh-{f}-{i}',family=f,split='fresh',params=r.uniform(.8,1.2,5).tolist()) for f in ('polynomial','local-knot','transverse-wave','gaussian') for i in range(2)]
def prepare(root,db):
    root.mkdir(parents=True,exist_ok=True)
    if (root/'input_meshes.json').exists():raise FileExistsError(root)
    before=hashlib.sha256(db.read_bytes()).hexdigest();conn=sqlite3.connect(db.resolve().as_uri()+'?mode=ro',uri=True);records=[];meshes={}
    for t in tasks():
        obs,val=observations(t);b=fit((('poly',3),('poly',3)),obs);r=conn.execute("SELECT spec FROM skills WHERE family=? AND version=? AND status='active'",(t['family'],P['version'])).fetchone();prior=json.loads(r[0]) if r else None;row=dict(task=t,baseline=b,policies={})
        for name,p in [('discovery',None),('memory',prior)]:
            start=time.perf_counter();m,tr=discover(obs,val,p);wall=time.perf_counter()-start;row['policies'][name]=dict(model=m,attempts=len(tr),wall=wall,qa=audit(t,mesh(t,m),m))
        for name,m in [('reference',None),('baseline',b),('adaptive',row['policies']['memory']['model'])]:meshes[t['id']+'-'+name]=mesh(t,m)
        records.append(row)
    conn.close();after=hashlib.sha256(db.read_bytes()).hexdigest();assert before==after
    (root/'input_meshes.json').write_text(json.dumps(meshes));(root/'fresh_math.json').write_text(json.dumps(dict(seed=SEED,memory_before=before,memory_after=after,records=records),indent=2))
def evaluate(root):
    report=json.loads((root/'fresh_math.json').read_text());native=json.loads((root/'native.json').read_text());rows=[]
    for r in report['records']:
        t=r['task'];row=dict(id=t['id'],family=t['family']);ref=t['id']+'-reference'
        for mode,model in [('baseline',r['baseline']),('adaptive',r['policies']['memory']['model'])]:
            key=t['id']+'-'+mode;q=audit(t,native[key],model);v={x:compare(root,key,ref,native[key],native[ref],x) for x in ('side','front','oblique')};row[mode]=dict(qa=q,views=v,passed=bool(q['pass_geometry'] and visual_pass(v)))
        for signal in ('silhouette','multimodal'):
            def score(mode):return sum((1-x['iou'])+(x['depth_max']+x['normal_p95_deg']/180 if signal=='multimodal' else 0) for x in [row[mode]['views'][v] for v in ('side','front')])
            row[signal+'_selection']=min(('baseline','adaptive'),key=score)
        rows.append(row)
    (root/'fresh_visual.json').write_text(json.dumps(dict(rows=rows,runtime=json.loads((root/'runtime.json').read_text())),indent=2))
if __name__=='__main__':
    root=Path(sys.argv[2]);prepare(root,Path(sys.argv[3])) if sys.argv[1]=='prepare' else evaluate(root)
