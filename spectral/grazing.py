"""Post-freeze diagnostic, retains original native depth gate; no model retuning."""
import json,sys
from pathlib import Path
import numpy as np

def run(root):
    n=json.loads((root/'native.json').read_text());rows=json.loads((root/'metric.json').read_text());out=[]
    for r in rows:
        k=r['id'];ref=n[k+'-reference']
        for mode in ('warp','uniform','metric'):
            a=n[k+'-'+mode]
            for view,loc in [('side',(0,-5,.6)),('front',(5,0,.6)),('oblique',(3,-4,3))]:
                d=np.array([0,0,.6])-loc;d=d/np.linalg.norm(d);pairs=np.array([(p,q) for p,q in zip(a['views'][view],ref['views'][view]) if p is not None and q is not None]);e=abs(pairs[:,0,0]-pairs[:,1,0]);inc=np.abs(pairs[:,1,1:]@d);i=int(np.argmax(e));fail=e>.001
                out.append(dict(id=k,mode=mode,view=view,depth_max=float(e[i]),incidence_at_max=float(inc[i]),failures=int(fail.sum()),grazing_failures=int((fail&(inc<.05)).sum()),common=len(e)))
    return out
if __name__=='__main__':print(json.dumps(run(Path(sys.argv[1])),indent=2))
