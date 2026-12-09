"""Replay frozen core experiments and additional native diagnostics; fresh output only."""
import json,sys,math
from pathlib import Path
import numpy as np
from certified.oracle import study
from certified.thb import study as thb
from certified.selection import calibrate,evaluate,design
from certified.xyz import run
from freeform.bench import shape
from discovery.fit import grid
from discovery.visual import compare,visual_pass
from freeform.oracle import weights
from fractions import Fraction as F

NARROW=[0.6999999999999998,0.11000000000000003,-0.06999999999999972,0.09999999999999999,0.029999999999999992,-3.066748791445149e-16,0.23098975274407826,0.6009305199958439,0.4862630946922961,0.040631196698912506,0.04786887259638924]
def save(p,x):p.write_text(json.dumps(x,indent=2))
def prepare(root,seeds):
    root.mkdir(parents=True,exist_ok=False);save(root/'seeds.json',seeds);save(root/'oracle.json',study(NARROW));save(root/'thb.json',thb());c=calibrate(seeds[0]);e=evaluate(seeds[1],c);save(root/'cal.json',c);save(root/'selection.json',e);run(root/'xyz',seeds[2]);prepare_noise(root)
def prepare_noise(root):
    rows=json.loads((root/'selection.json').read_text())['rows'][:3];out=root/'noise';out.mkdir(exist_ok=False);meshes={}
    for i,r in enumerate(rows):
        p=r['truth'];t=dict(terms=[],family='single');ref=lambda u,v:np.array([p[0]+p[1]*a+p[2]*b+p[3]*a*b+p[4]*a*a+p[5]*b*b+p[6]*math.exp(-((a-.35)/.14)**2-((b-.62)/.16)**2)+p[7]*math.exp(-((a-.69)/.17)**2-((b-.33)/.13)**2) for a,b in zip(u,v)])
        for label,fn in [('reference',ref),('linear',lambda u,v:design(u,v)@r['models'][0]),('robust',lambda u,v:design(u,v)@r['models'][1])]:meshes[f'noise-{i}-{label}']=shape(t,fn)
    save(out/'input_meshes.json',meshes)
def native_diagnostics(root):
    out=root/'noise';data=json.loads((out/'native.json').read_text());rows=json.loads((root/'selection.json').read_text())['rows'][:3];result=[]
    for i,r in enumerate(rows):
        ref=f'noise-{i}-reference';o=dict(id=i,selected=r['chosen'])
        for j,label in enumerate(('linear','robust')):
            k=f'noise-{i}-{label}';v={x:compare(out,k,ref,data[k],data[ref],x) for x in ('side','front','oblique')};err=float(np.max(np.linalg.norm(np.asarray(data[k]['vertices'])-data[ref]['vertices'],axis=1)));o[label]=dict(vertex_error=err,visual_pass=visual_pass(v),dense_error=r['errors'][j],views=v,full_pass=bool(err<=1e-4 and r['errors'][j]<=1e-4 and visual_pass(v)))
        result.append(o)
    save(out/'diagnostics.json',result)
    # Native vertex buffers, fixed seam at u=.5. Coarse one-sided estimator is diagnostic only.
    data=json.loads((root/'xyz/native.json').read_text());w=np.array(list(map(float,weights([F(i) for i in range(1,8)],2))));rows=[]
    for k,d in data.items():
        p=np.asarray(d['vertices']).reshape(65,17,3);a=np.einsum('i,ijk->jk',w,p[32-np.arange(1,8)])*64**2;b=np.einsum('i,ijk->jk',w,p[32+np.arange(1,8)])*64**2;rows.append(dict(id=k,max_sampled_jump=float(np.max(np.linalg.norm(a-b,axis=1)))))
    save(root/'xyz/seam-native-diagnostic.json',rows)
if __name__=='__main__':
    root=Path(sys.argv[2]);mode=sys.argv[1]
    if mode=='prepare':prepare(root,list(map(int,sys.argv[3:])))
    elif mode=='noise':prepare_noise(root)
    else:native_diagnostics(root)
