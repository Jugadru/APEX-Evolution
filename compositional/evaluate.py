"""Native QA; retain historical sampled gates even for exact C2 compact features."""
import json,sys
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from compositional.fit import feature
from compositional.certificate import certify
from freeform.oracle import sampled_jumps
from freeform.legacy_check import original_estimate
from discovery.audit import audit
from discovery.visual import compare,visual_pass


def evaluate(root,graphs):
    n=json.loads((root/'native.json').read_text());rows=json.loads((root/'math.json').read_text());out=[];dummy=dict(family='gaussian',params=[1]*5);s=sorted(set([1/3,2/3]+[j/16 for j in range(1,16)]))
    for r in rows:
        key=r['id'];ref=key+'-reference';terms=r['truth'];f=lambda u,v:.7+sum(a*feature(u,v,q,k) for k,q,a in terms);o=dict(id=key,reference_c2=max(sampled_jumps(f,s,h=.001)+sampled_jumps(f,s,h=.0005)+original_estimate(f,s)))
        for mode in ('random','structural'):
            k=key+'-'+mode;a=audit(dummy,n[k],None);e=float(np.max(abs(np.asarray(n[k]['vertices'])-np.asarray(n[ref]['vertices']))));v={x:compare(root,k,ref,n[k],n[ref],x) for x in ('side','front','oblique')};o[mode]=dict(vertex_error=e,views=v,topology=bool(a['manifold'] and not a['degenerate'] and a['volume']>0 and a['clearance']>0),passed=bool(r[mode]['passed'] and e<=1e-4 and a['manifold'] and not a['degenerate'] and a['volume']>0 and a['clearance']>0 and visual_pass(v)))
        out.append(o)
    (root/'visual.json').write_text(json.dumps(out,indent=2));rows=json.loads((graphs/'tasks.json').read_text());n=json.loads((graphs/'native.json').read_text());out=[]
    for r in rows:
        k=r['id']+'-candidate';ref=r['id']+'-reference';terms=[(kind,tuple(map(F,q)),F(a)) for kind,q,a in r['terms']];c=certify(n[k],terms,129);v={x:compare(graphs,k,ref,n[k],n[ref],x) for x in ('side','front','oblique')};out.append(dict(id=r['id'],certificate=c,views=v,passed=bool(c['position_pass'] and c['angular_pass'] and visual_pass(v))))
    (graphs/'visual.json').write_text(json.dumps(out,indent=2))
if __name__=='__main__':evaluate(Path(sys.argv[1]),Path(sys.argv[2]))
