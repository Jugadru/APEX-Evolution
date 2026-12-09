import sys,json
from pathlib import Path
from information.fit import spline_study,uncertainty
from information.xyz import source,evaluate
from certified.oracle import study
from certified.reproduce import NARROW
from certified.selection import design
from freeform.bench import shape
from discovery.visual import compare,visual_pass
import numpy as np

def save(p,x):p.write_text(json.dumps(x,indent=2))
def prepare(root,seeds):
    root.mkdir(exist_ok=False,parents=True);save(root/'seeds.json',seeds);save(root/'oracle.json',study(NARROW));save(root/'spline.json',spline_study(seeds[0]));uq=uncertainty(*seeds[1:3]);save(root/'uncertainty.json',uq);rows,meshes=source(seeds[3]);save(root/'xyz.json',rows)
    for i,r in enumerate(uq['groups']['matched'][:2]):
        for name,c in [('reference',r['truth'])]+[(k,v['coeff']) for k,v in r['models'].items()]:
            meshes[f'noise-{i}-{name}']=shape(dict(terms=[],family='single'),lambda u,v:design(u,v)@c)
    save(root/'input_meshes.json',meshes)
def native_audit(root):
    data=json.loads((root/'native.json').read_text());rows=json.loads((root/'xyz.json').read_text());uq=json.loads((root/'uncertainty.json').read_text());noise=[]
    for i,r in enumerate(uq['groups']['matched'][:2]):
        ref=f'noise-{i}-reference';o={}
        for name in ('anchored','uncorrected'):
            k=f'noise-{i}-{name}';v={x:compare(root,k,ref,data[k],data[ref],x) for x in ('side','front','oblique')};e=float(np.max(np.linalg.norm(np.asarray(data[k]['vertices'])-data[ref]['vertices'],axis=1)));o[name]=dict(views=v,native_error=e,dense=r['models'][name]['error'],passed=bool(e<=1e-4 and r['models'][name]['error']<=1e-4 and visual_pass(v)))
        noise.append(o)
    save(root/'visual.json',dict(xyz=evaluate(root,rows,data),noise=noise))
if __name__=='__main__':
    root=Path(sys.argv[2]);prepare(root,list(map(int,sys.argv[3:]))) if sys.argv[1]=='prepare' else native_audit(root)
