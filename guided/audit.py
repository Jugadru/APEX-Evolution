"""Native comparison and exact hidden-support witness; no retuning."""
import json,sys
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from discovery.audit import audit
from discovery.visual import compare,visual_pass
from discovery.fit import grid
from certified.oracle import study
from certified.reproduce import NARROW


def run(root):
    rows=json.loads((root/'math.json').read_text());n=json.loads((root/'native.json').read_text());out=[];dummy=dict(family='gaussian',params=[1]*5);v=np.array(grid(8,6,True)).T
    for r in rows:
        key=r['id'];ref=key+'-reference';row=dict(id=key)
        for mode in ('position','mixed','active'):
            k=key+'-'+mode;a=audit(dummy,n[k],None);e=float(np.max(abs(np.array(n[k]['vertices'])-np.array(n[ref]['vertices']))));views={x:compare(root,k,ref,n[k],n[ref],x) for x in ('side','front','oblique')};row[mode]=dict(vertex_error=e,views=views,topology=bool(a['manifold'] and not a['degenerate'] and a['volume']>0 and a['clearance']>0),passed=bool(r[mode]['passed'] and e<=1e-4 and a['manifold'] and not a['degenerate'] and a['volume']>0 and a['clearance']>0 and visual_pass(views)))
            if key=='narrow-ood':
                _,q,amp=r['terms'][0];cx,cy,s,t=map(F,q);sites=np.vstack([r[mode]['sites'],v]);row[mode]['exact_no_support']=all(((F(float(x))-cx)/s)**2+((F(float(y))-cy)/t)**2>=1 for x,y in sites);row[mode]['peak']=amp
        out.append(row)
    (root/'visual.json').write_text(json.dumps(out,indent=2));(root/'historical-oracle.json').write_text(json.dumps(study(NARROW),indent=2))
    return out
if __name__=='__main__':run(Path(sys.argv[1]))
