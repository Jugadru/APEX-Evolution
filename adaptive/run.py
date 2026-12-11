"""Frozen adaptive geometry benchmark; batch unchanged Blender adapter by shape."""
import json,sys
from pathlib import Path
from fractions import Fraction as F
from adaptive.tess import generate,certify
from adaptive.study import region,hidden,bias
from representation.seam import study
from spectral.metric import mesh
from discovery.visual import compare,visual_pass
from certified.oracle import study as oracle
from certified.reproduce import NARROW

def save(p,x):p.write_text(json.dumps(x,separators=(',',':')))
def prepare(root,seed):
    root.mkdir(parents=True,exist_ok=False);save(root/'seed.json',seed);save(root/'regions-reg.json',region(128910779,True));save(root/'regions-fresh.json',region(seed));save(root/'hidden.json',hidden(seed+1));save(root/'bias.json',bias(seed+2));save(root/'oracle.json',oracle(NARROW));rows=[]
    for tag,s in [('reg',2890916586),('fresh',seed+3)]:
        rr,_=study(s)
        for r in rr[:(3 if tag=='reg' else 2)]:
            key=tag+'-'+r['id'];a=r['amplitude'];out=root/key;out.mkdir();data={key+'-reference':mesh(a,0,0,513,129,'uniform'),key+'-prior':mesh(a,0,0,513,257,'uniform')};dims={'reference':[513,129],'prior':[513,257]}
            for name,b in [('coarse',F(1,100000)),('fine',F(1,500000))]:
                data[key+'-'+name],dims[name]=generate(a,b)
            save(out/'input_meshes.json',data);rows.append(dict(id=key,amplitude=a,dims=dims))
    save(root/'tess.json',rows)
def evaluate(root):
    out=[];runtime=[]
    for r in json.loads((root/'tess.json').read_text()):
        key=r['id'];p=root/key;n=json.loads((p/'native.json').read_text());ref=key+'-reference';row=dict(id=key)
        for name,dims in r['dims'].items():
            k=key+'-'+name;c=certify(n[k],*dims,r['amplitude']);v={x:compare(p,k,ref,n[k],n[ref],x) for x in ('side','front','oblique')};row[name]=dict(certificate=c,views=v,triangles=n[k]['triangles'],passed=bool(c['passed'] and visual_pass(v)))
        out.append(row);runtime.append(json.loads((p/'runtime.json').read_text()))
    save(root/'visual.json',dict(rows=out,runtime=runtime))
if __name__=='__main__':
    root=Path(sys.argv[2]);prepare(root,int(sys.argv[3])) if sys.argv[1]=='prepare' else evaluate(root)
