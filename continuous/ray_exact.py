"""Exact first-hit oracle for regular graph lattices, using represented native data."""
from fractions import Fraction as F
from bisect import bisect_left,bisect_right
import json,sys,math
from pathlib import Path

def slab(o,d,a,b):
    if d==0:return (F(0),F(20)) if a<=o<=b else None
    x,y=sorted(((a-o)/d,(b-o)/d));lo=max(x,F(0));hi=min(y,F(20));return (lo,hi) if lo<=hi else None

def triangle(o,d,p):
    a,b,c=p;ex,ey,ez=[y-x for x,y in zip(a,b)];fx,fy,fz=[y-x for x,y in zip(a,c)];n=(ey*fz-ez*fy,ez*fx-ex*fz,ex*fy-ey*fx);den=sum(x*y for x,y in zip(n,d));num=sum(x*(y-z) for x,y,z in zip(n,a,o))
    if not den:return None,not num
    t=num/den
    if not 0<=t<=20:return None,False
    x,y=[o[i]+t*d[i] for i in (0,1)];det=ex*fy-ey*fx;assert det!=0;u=((x-a[0])*fy-(y-a[1])*fx)/det;v=(ex*(y-a[1])-ey*(x-a[0]))/det
    return (t if u>=0 and v>=0 and u+v<=1 else None),False

def first(n,diag,o,d,nv):
    o,d=tuple(map(F,o)),tuple(map(F,d));vertices=n['vertices'];nu=len(vertices)//nv;x=[F(vertices[i*nv][0]) for i in range(nu)];y=[F(vertices[j][1]) for j in range(nv)];hits=[];tested=0;coplanar=False
    for i in range(nu-1):
        interval=slab(o[0],d[0],x[i],x[i+1]);
        if interval is None:continue
        lo,hi=sorted(o[1]+t*d[1] for t in interval)
        for j in range(max(0,bisect_left(y,lo)-1),min(nv-1,bisect_right(y,hi))):
            a=i*nv+j;b=a+nv;c=b+1;e=a+1;ts=((a,b,c),(a,c,e)) if diag[i*(nv-1)+j]=='0' else ((a,b,e),(b,c,e))
            for t in ts:
                r,co=triangle(o,d,[tuple(map(F,vertices[k])) for k in t]);tested+=1;coplanar|=co
                if r is not None:hits.append(r)
    return (min(hits) if hits else None),tested,coplanar

def requests(root):
    n=json.loads((root/'native.json').read_text());out=[]
    for r in json.loads((root/'tess.json').read_text()):
        key=r['id'];a=n[key+'-candidate'];b=n[key+'-reference']
        for view in ('side','front','oblique'):
            i=max((i for i,(x,y) in enumerate(zip(a['views'][view],b['views'][view])) if x is not None and y is not None),key=lambda i:abs(a['views'][view][i][0]-b['views'][view][i][0]));out.append(dict(id=key,view=view,pixel=i,native_depth=[a['views'][view][i][0],b['views'][view][i][0]]))
    (root/'ray_requests.json').write_text(json.dumps(out))

def run(root):
    n=json.loads((root/'native.json').read_text());capture=json.loads((root/'ray_capture.json').read_text());out=[]
    for r in capture['rays']:
        a,b=[r['id']+'-'+k for k in ('candidate','reference')];o,d=r['origin'],r['direction'];t,na,ca=first(n[a],capture['diagonals'][a],o,d,257);s,nb,cb=first(n[b],capture['diagonals'][b],o,d,129);norm=sum(F(x)**2 for x in d);q=(t-s)**2*norm if t is not None and s is not None else None;scale=math.sqrt(float(norm));row=dict(id=r['id'],view=r['view'],pixel=r['pixel'],tested=na+nb,coplanar=ca or cb,exact_squared=str(q),pass_exact=bool(q is not None and not ca and not cb and q<=F(1,1000)**2),exact_depth=None if q is None else math.sqrt(float(q)),native_depth=abs(r['native_depth'][0]-r['native_depth'][1]),native_hit_error=None if q is None else max(abs(float(t)*scale-r['native_depth'][0]),abs(float(s)*scale-r['native_depth'][1])))
        out.append(row)
    (root/'ray_exact.json').write_text(json.dumps(out,indent=2))
if __name__=='__main__':
    root=Path(sys.argv[2]);requests(root) if sys.argv[1]=='requests' else run(root)
