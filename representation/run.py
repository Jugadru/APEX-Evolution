import json,sys
from pathlib import Path
import numpy as np
from representation.fit import study,noise
from representation.seam import study as seams
from freeform.bench import shape
from freeform.oracle import sampled_jumps
from freeform.legacy_check import original_estimate
from discovery.audit import audit
from discovery.visual import compare,visual_pass
from certified.oracle import study as oracle
from certified.reproduce import NARROW


def save(p,x):p.write_text(json.dumps(x,indent=2))
def prepare(root,seeds):
    root.mkdir(exist_ok=False,parents=True);save(root/'seeds.json',seeds);rows,models=study(seeds[0]);meshes={};s=sorted(set([1/3,2/3]+[i/16 for i in range(1,16)]));dummy=dict(family='gaussian',params=[1]*5)
    for r in rows:
        for label,f in zip(('reference','baseline','adaptive'),models[r['id']]):
            meshes[r['id']+'-'+label]=shape(dummy,f);r[label+'_c2']=max(sampled_jumps(f,s,h=.001)+sampled_jumps(f,s,h=.0005)+original_estimate(f,s))
        r['math_pass']=bool(r['dense']<=1e-4 and r['adaptive_c2']<=.003 and not r['abstain'])
    sr,sm=seams(seeds[2]);meshes.update(sm);save(root/'math.json',rows);save(root/'noise.json',noise(seeds[1]));save(root/'seams.json',sr);save(root/'oracle.json',oracle(NARROW));save(root/'input_meshes.json',meshes)
def evaluate(root):
    rows=json.loads((root/'math.json').read_text());sr=json.loads((root/'seams.json').read_text());data=json.loads((root/'native.json').read_text());out=[];dummy=dict(family='gaussian',params=[1]*5)
    for r in rows:
        key=r['id'];ref=key+'-reference';o=dict(id=key,selected=r['selected'])
        for label in ('baseline','adaptive'):
            k=key+'-'+label;n=data[k];a=audit(dummy,n,None);e=float(np.max(np.linalg.norm(np.asarray(n['vertices'])-np.asarray(data[ref]['vertices']),axis=1)));v={x:compare(root,k,ref,n,data[ref],x) for x in ('side','front','oblique')};dense=r['dense'] if label=='adaptive' else r['options'][0]['dense'];o[label]=dict(vertex_error=e,views=v,topology={i:a[i] for i in ('manifold','degenerate','volume','clearance')},passed=bool(e<=1e-4 and dense<=1e-4 and r[label+'_c2']<=.003 and a['manifold'] and not a['degenerate'] and a['volume']>0 and a['clearance']>0 and visual_pass(v) and (label=='baseline' or not r['abstain'])))
        out.append(o)
    so=[]
    for r in sr:
        key=r['id'];ref=key+'-reference';o=dict(id=key)
        for label in ('adaptive','negative'):
            k=key+'-'+label;v={x:compare(root,k,ref,data[k],data[ref],x) for x in ('side','front','oblique')};o[label]=dict(views=v,visual_pass=visual_pass(v),analytic_g2=r['metrics'][label]['tensor_jump']<=.003)
        so.append(o)
    save(root/'visual.json',dict(height=out,seams=so,runtime=json.loads((root/'runtime.json').read_text())))
if __name__=='__main__':
    root=Path(sys.argv[2]);prepare(root,list(map(int,sys.argv[3:]))) if sys.argv[1]=='prepare' else evaluate(root)
