import json,sys
from pathlib import Path
import numpy as np
from spectral.study import waves,thb,differential
from spectral.metric import paired
from freeform.bench import shape
from discovery.audit import audit
from discovery.visual import compare,visual_pass
from certified.oracle import study
from certified.reproduce import NARROW

def save(p,x):p.write_text(json.dumps(x,separators=(',',':')))
def prepare(root,seeds):
    root.mkdir(parents=True,exist_ok=False);save(root/'seeds.json',seeds);r,m,alias=waves(seeds[0]);save(root/'waves.json',r);save(root/'alias.json',alias);save(root/'thb.json',thb(seeds[1]));save(root/'noise.json',differential(seeds[2]));s,meshes=paired(seeds[3]);save(root/'metric.json',s);save(root/'oracle.json',study(NARROW));dummy=dict(family='gaussian',params=[1]*5)
    for key,(f,g) in m.items():
        for label,fn in [('reference',f),('adaptive',g)]:meshes[key+'-'+label]=shape(dummy,fn)
    save(root/'input_meshes.json',meshes)
def evaluate(root):
    n=json.loads((root/'native.json').read_text());w=json.loads((root/'waves.json').read_text());s=json.loads((root/'metric.json').read_text());out=[];dummy=dict(family='gaussian',params=[1]*5)
    def views(k,ref):return {v:compare(root,k,ref,n[k],n[ref],v) for v in ('side','front','oblique')}
    for r in w:
        key=r['id'];k=key+'-adaptive';ref=key+'-reference';v=views(k,ref);err=float(np.max(np.abs(np.asarray(n[k]['vertices'])-np.asarray(n[ref]['vertices']))));a=audit(dummy,n[k],None);out.append(dict(id=key,views=v,vertex_error=err,passed=bool(r['passed'] and err<=1e-4 and a['manifold'] and not a['degenerate'] and a['volume']>0 and a['clearance']>0 and visual_pass(v))))
    m=[]
    for r in s:
        key=r['id'];ref=key+'-reference';row=dict(id=key)
        for label in ('warp','uniform','metric'):
            k=key+'-'+label;v=views(k,ref);row[label]=dict(views=v,passed=visual_pass(v),triangles=n[k]['triangles'])
        m.append(row)
    save(root/'visual.json',dict(waves=out,metric=m,runtime=json.loads((root/'runtime.json').read_text())))
if __name__=='__main__':
    root=Path(sys.argv[2]);prepare(root,list(map(int,sys.argv[3:]))) if sys.argv[1]=='prepare' else evaluate(root)
