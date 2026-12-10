import json,sys
from pathlib import Path
import numpy as np
from continuous.study import wave_study,thb_discover,bias_study
from continuous.tess import paired,certify_vertices
from freeform.bench import shape
from discovery.audit import audit
from discovery.visual import compare,visual_pass
from certified.oracle import study
from certified.reproduce import NARROW

def save(p,x):p.write_text(json.dumps(x,separators=(',',':')))
def prepare(root,seeds):
    root.mkdir(parents=True,exist_ok=False);save(root/'seeds.json',seeds);r,m,h=wave_study(seeds[0]);save(root/'waves.json',r);save(root/'hidden.json',h);save(root/'thb.json',thb_discover(seeds[1]));save(root/'bias.json',bias_study(seeds[2]));s,meshes=paired(seeds[3]);save(root/'tess.json',s);save(root/'oracle.json',study(NARROW));dummy=dict(family='gaussian',params=[1]*5)
    for key,fs in m.items():
        for label,f in zip(('reference','baseline','candidate'),fs):meshes[key+'-'+label]=shape(dummy,f)
    save(root/'input_meshes.json',meshes)
def lattice(n,nu,nv):
    expected=[[i*nv+j,(i+1)*nv+j,(i+1)*nv+j+1,i*nv+j+1] for i in range(nu-1) for j in range(nv-1)]
    return n['faces']==expected and n['triangles']==2*(nu-1)*(nv-1)
def evaluate(root):
    n=json.loads((root/'native.json').read_text());w=json.loads((root/'waves.json').read_text());s=json.loads((root/'tess.json').read_text());out=[];dummy=dict(family='gaussian',params=[1]*5)
    def views(k,ref):return {v:compare(root,k,ref,n[k],n[ref],v) for v in ('side','front','oblique')}
    for r in w:
        key=r['id'];k=key+'-candidate';ref=key+'-reference';v=views(k,ref);err=float(np.max(np.abs(np.asarray(n[k]['vertices'])-np.asarray(n[ref]['vertices']))));a=audit(dummy,n[k],None);out.append(dict(id=key,views=v,vertex_error=err,passed=bool(r['passed'] and err<=1e-4 and a['manifold'] and not a['degenerate'] and a['volume']>0 and a['clearance']>0 and visual_pass(v)),baseline_views=views(key+'-baseline',ref)))
    m=[]
    for r in s:
        key=r['id'];ref=key+'-reference';k=key+'-candidate';v=views(k,ref);cert=certify_vertices(n[k]['vertices'],513,257,r['amplitude']);refcert=certify_vertices(n[ref]['vertices'],513,129,r['amplitude']);row=dict(id=key,views=v,passed=bool(visual_pass(v) and cert['pass_bound'] and lattice(n[k],513,257)),lattice=lattice(n[k],513,257),certificate=cert,reference_certificate=refcert,grazing=[])
        for view,loc in [('side',(0,-5,.6)),('front',(5,0,.6)),('oblique',(3,-4,3))]:
            d=np.array([0,0,.6])-loc;d=d/np.linalg.norm(d);pairs=np.array([(p,q) for p,q in zip(n[k]['views'][view],n[ref]['views'][view]) if p is not None and q is not None]);e=abs(pairs[:,0,0]-pairs[:,1,0]);inc=np.abs(pairs[:,1,1:]@d);fail=e>.001;row['grazing'].append(dict(view=view,failures=int(fail.sum()),low_incidence=int((fail&(inc<.05)).sum()),incidence_at_max=float(inc[np.argmax(e)])))
        m.append(row)
    save(root/'visual.json',dict(waves=out,tess=m,runtime=json.loads((root/'runtime.json').read_text())))
if __name__=='__main__':
    p=Path(sys.argv[2]);prepare(p,list(map(int,sys.argv[3:]))) if sys.argv[1]=='prepare' else evaluate(p)
