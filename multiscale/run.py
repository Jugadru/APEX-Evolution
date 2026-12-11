"""Benchmark preparation and native QA. Fresh seeds only after source freeze."""
import json,sys
from pathlib import Path
import numpy as np
from multiscale.study import hybrid,hidden,bias
from multiscale.certify import differential,grazing
from adaptive.revision import generate
from spectral.metric import mesh
from freeform.bench import shape
from discovery.audit import audit
from discovery.visual import compare,visual_pass
from certified.oracle import study as oracle
from certified.reproduce import NARROW

def save(p,x):p.write_text(json.dumps(x,separators=(',',':')))
def prepare(root,seed):
    root.mkdir(exist_ok=False,parents=True);save(root/'seed.json',seed);r,m=hybrid(seed);save(root/'hybrid.json',r);save(root/'hidden.json',hidden(seed+1));save(root/'bias.json',bias(seed+2));save(root/'grazing.json',grazing(seed+3));save(root/'oracle.json',oracle(NARROW))
    p=root/'hybrid';p.mkdir();meshes={};dummy=dict(family='gaussian',params=[1]*5)
    for key,fs in m.items():
        for label,f in zip(('reference','baseline','candidate'),fs):meshes[key+'-'+label]=shape(dummy,f)
    save(p/'input_meshes.json',meshes)
    rows=[];rng=np.random.default_rng(seed+4)
    for i in range(2):
        a=float(rng.uniform(.08,.18));key='fresh-graph-'+str(i);p=root/key;p.mkdir();g,d=generate(a);save(p/'input_meshes.json',{key+'-reference':mesh(a,0,0,513,129,'uniform'),key+'-coarse':g});rows.append(dict(id=key,amplitude=a,dims={'reference':[513,129],'coarse':d}))
    save(root/'tess.json',rows)

def evaluate(root):
    p=root/'hybrid';n=json.loads((p/'native.json').read_text());rows=json.loads((root/'hybrid.json').read_text());out=[];dummy=dict(family='gaussian',params=[1]*5)
    for r in rows:
        key=r['id'];ref=key+'-reference';row=dict(id=key)
        for label in ('baseline','candidate'):
            k=key+'-'+label;a=audit(dummy,n[k],None);err=float(np.max(abs(np.asarray(n[k]['vertices'])-np.asarray(n[ref]['vertices']))));v={x:compare(p,k,ref,n[k],n[ref],x) for x in ('side','front','oblique')};row[label]=dict(vertex_error=err,views=v,topology=bool(a['manifold'] and not a['degenerate'] and a['volume']>0 and a['clearance']>0),passed=bool(label=='candidate' and r['passed'] and err<=1e-4 and a['manifold'] and not a['degenerate'] and a['volume']>0 and a['clearance']>0 and visual_pass(v)))
        out.append(row)
    save(root/'hybrid-native.json',out);out=[]
    for r in json.loads((root/'tess.json').read_text()):
        key=r['id'];p=root/key;n=json.loads((p/'native.json').read_text());k=key+'-coarse';ref=key+'-reference';d=differential(n[k],*r['dims']['coarse'],r['amplitude']);v={x:compare(p,k,ref,n[k],n[ref],x) for x in ('side','front','oblique')};out.append(dict(id=key,certificate=d,views=v,passed=bool(d['dual_pass'] and d['triangles']<262144 and visual_pass(v))))
    save(root/'tess-native.json',out)
if __name__=='__main__':
    root=Path(sys.argv[2]);prepare(root,int(sys.argv[3])) if sys.argv[1]=='prepare' else evaluate(root)
