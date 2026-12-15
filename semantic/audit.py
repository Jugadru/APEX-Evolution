"""Supplemental audits on native decoded geometry, no selection or retuning."""
import json,sys
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from discovery.audit import audit
from discovery.visual import compare,visual_pass
from semantic.certificate import certify
from certified.oracle import study
from certified.reproduce import NARROW


def reflection(a,b):
    p=np.array([(x[1:],y[1:]) for x,y in zip(a,b) if x is not None and y is not None]);out=[]
    if not len(p):return None
    n,m=p[:,0],p[:,1];n/=np.linalg.norm(n,axis=1)[:,None];m/=np.linalg.norm(m,axis=1)[:,None]
    for v in ([0,0,1],[.6,0,.8]):
        v=np.array(v);r=v-2*(n@v)[:,None]*n;s=v-2*(m@v)[:,None]*m;angle=np.degrees(np.arctan2(np.linalg.norm(np.cross(r,s),axis=1),np.sum(r*s,axis=1)));out.append(dict(max=float(max(angle)),p95=float(np.percentile(angle,95))))
    return out


def run(fit,graph):
    rows=json.loads((fit/'math.json').read_text());n=json.loads((fit/'native.json').read_text());out=[];dummy=dict(family='gaussian',params=[1]*5)
    for r in rows:
        key=r['id'];ref=key+'-reference';row=dict(id=key)
        for mode in ('radial','semantic','semantic-active'):
            k=key+'-'+mode;a=audit(dummy,n[k],None);e=float(np.max(abs(np.array(n[k]['vertices'])-np.array(n[ref]['vertices']))));v={x:compare(fit,k,ref,n[k],n[ref],x) for x in ('side','front','oblique')};refl={x:reflection(n[k]['views'][x],n[ref]['views'][x]) for x in v};topology=bool(a['manifold'] and not a['degenerate'] and a['volume']>0 and a['clearance']>0);row[mode]=dict(vertex_error=e,views=v,reflection=refl,topology=topology,passed=bool(r[mode]['passed'] and e<=1e-4 and topology and visual_pass(v)))
        out.append(row)
    (fit/'visual.json').write_text(json.dumps(out,indent=2));(fit/'historical-oracle.json').write_text(json.dumps(study(NARROW),indent=2))
    tasks=json.loads((graph/'tasks.json').read_text());n=json.loads((graph/'native.json').read_text());out=[]
    for r in tasks:
        k=r['id']+'-candidate';ref=r['id']+'-reference';terms=tuple((int(p[0]),*map(F,p[1:])) for p in r['terms']);x,y=[list(map(F,r[c])) for c in ('x','y')];q=certify(n[k],terms,x,y);v={c:compare(graph,k,ref,n[k],n[ref],c) for c in ('side','front','oblique')};refl={c:reflection(n[k]['views'][c],n[ref]['views'][c]) for c in v};out.append(dict(id=r['id'],certificate=q,views=v,reflection=refl,reference_triangles=n[ref]['triangles'],passed=bool(q['passed'] and visual_pass(v) and q['triangles']<n[ref]['triangles'])))
    (graph/'visual.json').write_text(json.dumps(out,indent=2))
    # Physical G2 witness for a known common C4/C6 graph; separate exact negative.
    # z=.7+x/4+y/8+.02*max(x,0)^2, across x=0. Same first jet, Hxx jump .04.
    # Normal curvature along x = Hxx/(sqrt(1+gx²+gy²)*(1+gx²)); sqrt<2.
    lower=F(1,25)/(2*(1+F(1,16)))
    (graph/'seam.json').write_text(json.dumps(dict(common_graph='compact C4/C6 composition, same physical graph on both sides, hence same metric, normal and second fundamental form',negative_lower=str(lower),negative_lower_float=float(lower),negative_rejected=lower>F(3,1000)),indent=2))
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
