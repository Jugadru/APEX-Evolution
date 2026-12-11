"""Separate affine graph reserve; preserve original near-flat native failures."""
import json,sys
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from compositional.certificate import fixtures,certify
from discovery.visual import compare,visual_pass


def prepare(root,seed):
    root.mkdir(exist_ok=False);rows,meshes=fixtures(seed)
    for m in meshes.values():
        p=np.asarray(m['vertices']);p[:,2]+=p[:,0]/4+p[:,1]/8;m['vertices']=p.tolist()
    (root/'tasks.json').write_text(json.dumps(rows));(root/'input_meshes.json').write_text(json.dumps(meshes))


def evaluate(root):
    rows=json.loads((root/'tasks.json').read_text());n=json.loads((root/'native.json').read_text());out=[]
    for r in rows:
        k=r['id']+'-candidate';ref=r['id']+'-reference';m=n[k];p=np.asarray(m['vertices']);z=p[:,2].copy();offset=p[:,0]/4+p[:,1]/8;p[:,2]-=offset
        # All decoded coordinates and offsets fit exactly into a dyadic 2^-40 grid.
        S=2**40;assert np.all(z*S==np.floor(z*S)) and np.all(offset*S==np.floor(offset*S)) and np.array_equal(p[:,2]*S,z*S-offset*S)
        terms=[(kind,tuple(map(F,q)),F(a)) for kind,q,a in r['terms']];c=certify(dict(m,vertices=p.tolist()),terms,129)
        # An affine function has zero Hessian and interpolates exactly; slope
        # cancels in the gradient error. Curvature row sum remains an upper bound.
        v={x:compare(root,k,ref,m,n[ref],x) for x in ('side','front','oblique')};out.append(dict(id=r['id'],certificate=c,views=v,passed=bool(c['position_pass'] and c['angular_pass'] and visual_pass(v))))
    (root/'visual.json').write_text(json.dumps(out,indent=2))
if __name__=='__main__':
    root=Path(sys.argv[2]);prepare(root,int(sys.argv[3])) if sys.argv[1]=='prepare' else evaluate(root)
