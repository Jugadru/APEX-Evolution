"""Dual-bound station placement; keep both original global and local certificates."""
import json,sys,math
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from adaptive.tess import strip,certify
from representation.seam import graph,study
from spectral.metric import mesh
from discovery.visual import compare,visual_pass


def caps(a):
    xx=6*a/.35**2+.18;yy=6*a/.4**2;xy=4*a/(.35*.4);ratio=math.sqrt(yy/xx);dy=.99*math.sqrt(8*.000085/(xx*ratio**2+2*xy*ratio+yy));return ratio*dy,dy

def stations(a,axis,cap):
    ends=[-.8,0.,.8] if axis==0 else [-.6,.6];ends=list(map(float,np.asarray(ends,dtype=np.float32)));out=[ends[0]];budget=F(1,100000)
    for end in ends[1:]:
        while out[-1]<end:
            x=out[-1];h=min(cap,end-x);y=float(np.float32(min(end,x+h)))
            if y-x>cap:y=float(np.nextafter(np.float32(y),np.float32(-np.inf)))
            if strip(x,y,a,axis)>budget:
                lo=x;hi=y
                for _ in range(16):
                    mid=float(np.float32((lo+hi)/2))
                    if mid<=lo or mid>=hi:break
                    if strip(x,mid,a,axis)<=budget:lo=mid
                    else:hi=mid
                y=lo
            assert x<y<=end and y-x<=cap and strip(x,y,a,axis)<=budget;out.append(y)
    return out

def generate(a):
    x,y=[stations(a,i,c) for i,c in enumerate(caps(a))];nu,nv=len(x),len(y);X,Y=np.meshgrid(x,y,indexing='ij');p=np.column_stack([X.ravel(),Y.ravel(),graph(X.ravel(),Y.ravel(),a)]);faces=[[i*nv+j,(i+1)*nv+j,(i+1)*nv+j+1,i*nv+j+1] for i in range(nu-1) for j in range(nv-1)]
    return dict(vertices=p.tolist(),faces=faces),(nu,nv)

def prepare(root,old,seed):
    root.mkdir(exist_ok=False);rows=json.loads((old/'tess.json').read_text());r,_=study(seed);rows += [dict(id='reserve-'+x['id'],amplitude=x['amplitude']) for x in r[:2]]
    for row in rows:
        k=row['id'];a=row['amplitude'];p=root/k;p.mkdir();data={k+'-reference':mesh(a,0,0,513,129,'uniform')};data[k+'-coarse'],dims=generate(a);row['dims']={'reference':[513,129],'coarse':dims}
        if k.startswith('reserve'):
            data[k+'-prior']=mesh(a,0,0,513,257,'uniform');row['dims']['prior']=[513,257]
        (p/'input_meshes.json').write_text(json.dumps(data,separators=(',',':')))
    (root/'tess.json').write_text(json.dumps(rows));(root/'seed.json').write_text(json.dumps(seed))
def evaluate(root):
    rows=[];rt=[]
    for row in json.loads((root/'tess.json').read_text()):
        k=row['id'];p=root/k;n=json.loads((p/'native.json').read_text());r=dict(id=k)
        for label,dims in row['dims'].items():
            key=k+'-'+label;ref=k+'-reference';c=certify(n[key],*dims,row['amplitude']);v={x:compare(p,key,ref,n[key],n[ref],x) for x in ('side','front','oblique')};count=n[key]['triangles'];r[label]=dict(certificate=c,triangles=count,views=v,dual_pass=bool(c['passed'] and c['prior_global_bound']<=.0001 and visual_pass(v)),reduced=count<262144)
        rows.append(r);rt.append(json.loads((p/'runtime.json').read_text()))
    (root/'visual.json').write_text(json.dumps(dict(rows=rows,runtime=rt),indent=2))
if __name__=='__main__':
    root=Path(sys.argv[2]);prepare(root,Path(sys.argv[3]),int(sys.argv[4])) if sys.argv[1]=='prepare' else evaluate(root)
