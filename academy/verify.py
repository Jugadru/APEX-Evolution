"""Independent analytic target and mesh checks; no generator import."""
import math, collections, json
from pathlib import Path
P=json.loads(Path(__file__).with_name('protocol.json').read_text())
def qa(t,m):
    v=m['vertices']; f=m['faces']; edges=collections.Counter(); orient=collections.Counter(); bad=0; vol=0
    nu,nv=P['grid_u'],P['grid_v']; layer=(nu+1)*(nv+1)
    if len(v)!=2*layer or len(f)!=2*nu*nv+2*(nu+nv) or any(len(p)!=3 or not all(math.isfinite(x) for x in p) for p in v) or any(len(face)!=4 or len(set(face))!=4 or any(type(i)!=int or not 0<=i<len(v) for i in face) for face in f):
        return dict(max_error=1e9,degenerate=-1,manifold=False,signed_volume=0,min_clearance=0,pass_geometry=False)
    grid=all(abs(p[0]-(2*(i//(nv+1))/nu-1))<1e-6 and abs(p[1]-.6*(2*(i%(nv+1))/nv-1))<1e-6 and abs(v[layer+i][2])<1e-6 and abs(v[layer+i][0]-p[0])<1e-6 and abs(v[layer+i][1]-p[1])<1e-6 for i,p in enumerate(v[:layer]))
    for face in f:
        for a,b in zip(face,face[1:]+face[:1]): edges[tuple(sorted((a,b)))]+=1;orient[tuple(sorted((a,b)))]+=1 if a<b else -1
        for i in range(1,len(face)-1):
            a,b,c=[v[j] for j in (face[0],face[i],face[i+1])]; ab=[b[k]-a[k] for k in range(3)];ac=[c[k]-a[k] for k in range(3)];cross=[ab[1]*ac[2]-ab[2]*ac[1],ab[2]*ac[0]-ab[0]*ac[2],ab[0]*ac[1]-ab[1]*ac[0]]
            bad+=sum(x*x for x in cross)<=1e-20;vol+=sum(a[k]*cross[k] for k in range(3))/6
    nu,nv=P['grid_u'],P['grid_v']; layer=(nu+1)*(nv+1); err=0; clearance=1e9
    for x,y,z in v[:layer]:
        u=(x+1)/2;w=y/.6; a,b,c,d,e,g=t['coeff']; h=((d*u+c)*u+b)*u+a
        if t['family']=='local': h+=e*max(u-1/3,0)**3+g*max(u-2/3,0)**3
        if t['family']=='ood': h+=.16*math.sin(4*math.pi*u)
        err=max(err,abs(z-(h*(1-.35*w*w)+.08*(w+1)*u)));clearance=min(clearance,z)
    manifold=all(n==2 and orient[k]==0 for k,n in edges.items());finite=all(math.isfinite(x) for p in v for x in p)
    return dict(max_error=err,degenerate=bad,manifold=manifold,signed_volume=vol,min_clearance=clearance,pass_geometry=grid and finite and manifold and bad==0 and vol>0 and clearance>0 and err<=P['height_tolerance'])

def continuity(m):
    # Reconstruct each cubic side independently from four mesh samples.
    # C0/C1/C2 in the common u parameter; sufficient for G0/G1/G2 on regular top patches.
    nu,nv=P['grid_u'],P['grid_v']; h=1/nu; v=m['vertices']; jumps=[0.,0.,0.]
    weights=((4,-6,4,-1),(-13/3,19/2,-7,11/6),(3,-8,7,-2))
    for k in (nu//3,2*nu//3):
        for j in range(nv+1):
            left=[v[(k-i)*(nv+1)+j][2] for i in range(1,5)]
            right=[v[(k+i)*(nv+1)+j][2] for i in range(1,5)]
            for d,w in enumerate(weights):
                a=sum(x*y for x,y in zip(w,left))*(-1)**d/h**d;b=sum(x*y for x,y in zip(w,right))/h**d
                jumps[d]=max(jumps[d],abs(a-b))
    return jumps
