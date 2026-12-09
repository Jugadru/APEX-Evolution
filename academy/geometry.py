"""Original synthetic closed-surface exercises. Standard library only."""
import math, random, json
from pathlib import Path
P=json.loads(Path(__file__).with_name('protocol.json').read_text())
K=(0,0,0,0,1/3,2/3,1,1,1,1)
METHODS=('bezier','bspline')
def basis(method,u):
    if method=='bezier': return [(1-u)**3,3*u*(1-u)**2,3*u*u*(1-u),u**3]
    if method!='bspline': raise ValueError(method)
    if u==1: return [0]*5+[1]
    b=[float(K[i]<=u<K[i+1]) for i in range(9)]
    for p in range(1,4):
        b=[((u-K[i])/(K[i+p]-K[i])*b[i] if K[i+p]>K[i] else 0)+((K[i+p+1]-u)/(K[i+p+1]-K[i+1])*b[i+1] if K[i+p+1]>K[i+1] else 0) for i in range(len(b)-1)]
    return b

def solve(a,b):
    m=[list(row)+[y] for row,y in zip(a,b)]; n=len(m)
    for i in range(n):
        j=max(range(i,n),key=lambda j:abs(m[j][i]));m[i],m[j]=m[j],m[i]
        d=m[i][i]
        if abs(d)<1e-12: raise ValueError('singular')
        m[i]=[x/d for x in m[i]]
        for j in range(n):
            if j!=i:
                d=m[j][i];m[j]=[x-d*y for x,y in zip(m[j],m[i])]
    return [row[-1] for row in m]

def reference(t,u):
    a,b,c,d,e,f=t['coeff']; y=a+b*u+c*u*u+d*u**3
    if t['family']=='local': y+=e*max(0,u-1/3)**3+f*max(0,u-2/3)**3
    if t['family']=='ood': y+=0.16*math.sin(4*math.pi*u)
    return y

def fit(t,method):
    us=[i/12 for i in range(13)]; rows=[basis(method,u) for u in us]; ys=[reference(t,u) for u in us]; n=len(rows[0])
    return solve([[sum(r[i]*r[j] for r in rows) for j in range(n)] for i in range(n)],[sum(r[i]*y for r,y in zip(rows,ys)) for i in range(n)])

def profile(method,c,u): return sum(a*b for a,b in zip(basis(method,u),c))
def height(y,u,v): return y*(1-.35*v*v)+.08*(v+1)*u

def tasks():
    r=random.Random(P['seed']); out=[]
    for family in ('global','local','ood'):
        splits=[('ood',P['ood'])] if family=='ood' else [(s,P[s+'_per_family']) for s in ('train','validation','heldout')]
        for split,n in splits:
            for i in range(n):
                coeff=[r.uniform(.72,.85),r.uniform(-.2,.2),r.uniform(-.2,.2),r.uniform(-.2,.2),r.uniform(2.4,3.0),r.uniform(-12,-10)]
                out.append(dict(id=f'{family}-{split}-{i}',family=family,split=split,coeff=coeff))
    return out

def mesh(t,method):
    nu,nv=P['grid_u'],P['grid_v']; c=fit(t,method) if method!='reference' else None
    verts=[]; faces=[]; layer=(nu+1)*(nv+1)
    for top in (True,False):
        for i in range(nu+1):
            u=i/nu; y=reference(t,u) if c is None else profile(method,c,u)
            for j in range(nv+1):
                v=2*j/nv-1;verts.append((2*u-1,.6*v,height(y,u,v) if top else 0))
    for i in range(nu):
        for j in range(nv):
            a=i*(nv+1)+j;b=a+nv+1; q=(a,b,b+1,a+1)
            faces.extend([q,tuple(x+layer for x in reversed(q))])
    ring=[i*(nv+1) for i in range(nu+1)]+[nu*(nv+1)+j for j in range(1,nv+1)]+[i*(nv+1)+nv for i in range(nu-1,-1,-1)]+list(range(nv-1,0,-1))
    for a,b in zip(ring,ring[1:]+ring[:1]):faces.append((b,a,a+layer,b+layer))
    return dict(vertices=verts,faces=faces,controls=c)
