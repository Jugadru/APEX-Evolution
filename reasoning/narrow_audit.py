"""Native checks for the separately frozen narrow-feature reserve."""
import json,sys
from pathlib import Path
import numpy as np
from discovery.audit import audit
from discovery.visual import compare,visual_pass


def run(root,previous):
    rows=json.loads((root/'math.json').read_text());n=json.loads((root/'native.json').read_text());old=json.loads((previous/'native.json').read_text());out=[];dummy=dict(family='gaussian',params=[1]*5)
    for r in rows:
        key=r['id'];ref=key+'-reference';row=dict(id=key)
        if key=='reg-narrow':row['reference_identical']=n[ref]['vertices']==old['fresh-3-reference']['vertices']
        for mode in ('random','cover','probe'):
            k=key+'-'+mode;a=audit(dummy,n[k],None);e=float(np.max(abs(np.array(n[k]['vertices'])-np.array(n[ref]['vertices']))));views={x:compare(root,k,ref,n[k],n[ref],x) for x in ('side','front','oblique')};row[mode]=dict(vertex_error=e,views=views,topology=bool(a['manifold'] and not a['degenerate'] and a['volume']>0 and a['clearance']>0),passed=bool(r[mode]['passed'] and e<=1e-4 and a['manifold'] and not a['degenerate'] and a['volume']>0 and a['clearance']>0 and visual_pass(views)))
        out.append(row)
    (root/'visual.json').write_text(json.dumps(out,indent=2));return out
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))


def replay_budget(root,seed):
    # Exact deterministic simulator replay: every repeated request reads cached
    # observations, so no additional scalar information is purchased.
    from reasoning.narrow import acquire
    from guided.study import truth
    rows=json.loads((root/'math.json').read_text());out=[]
    for i,r in enumerate(rows):
        for mode in ('random','cover','probe'):
            cache={};calls=0
            def f(u,v,ch):
                nonlocal calls
                z=[]
                for a,b,c in zip(u,v,ch):
                    key=(float(a),float(b),int(c));calls+=1
                    if key not in cache:cache[key]=float(truth(r['terms'],np.array([a]),np.array([b]),np.array([c]))[0])
                    z.append(cache[key])
                return np.array(z)
            p,z,v,w=acquire(f,seed+i,mode);same=np.array_equal(p,np.array(r[mode]['sites'])) and np.array_equal(z,np.array(r[mode]['values']));out.append(dict(id=r['id'],mode=mode,slots=len(z)+len(w),simulator_requests=calls,unique_purchases=len(cache),same_transcript=bool(same)))
    return out
