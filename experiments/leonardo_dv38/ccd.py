"""Conservative exact-integer interval certificate for linear triangle motion.
No code copied from external implementations. A failure to prove is NOT a proof of contact.
"""
from itertools import combinations, product
from math import isqrt
from numbers import Integral
from collections import Counter

def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def mul(a,k): return tuple(x*k for x in a)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def cross(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def edges(a): return [sub(a[(i+1)%3],a[i]) for i in range(3)]
def normal(a): return cross(sub(a[1],a[0]),sub(a[2],a[0]))
def axis_candidates(a,b):
    ea,eb=edges(a),edges(b); na,nb=normal(a),normal(b)
    yield from [(1,0,0),(0,1,0),(0,0,1),na,nb]
    for e,f in product(ea,eb): yield cross(e,f)
    for e in ea+eb:
        yield cross(na,e); yield cross(nb,e)
    # candidate directions for positive clearance; exact acceptance independent of completeness
    for p,q in product(a,b): yield sub(p,q)
    for p in a:
        for i,e in enumerate(eb): yield cross(e,cross(sub(p,b[i]),e))
    for p in b:
        for i,e in enumerate(ea): yield cross(e,cross(sub(p,a[i]),e))

def quad2(e0,e1,f0,f1,n):
    return (2*dot(cross(e0,f0),n),dot(add(cross(e0,f1),cross(e1,f0)),n),2*dot(cross(e1,f1),n))
def area_ok(a,b,D,min_area):
    e0,f0=sub(a[1],a[0]),sub(a[2],a[0]); e1,f1=sub(b[1],b[0]),sub(b[2],b[0])
    n=cross(add(e0,e1),add(f0,f1)); lo=min(quad2(e0,e1,f0,f1,n))
    # coeffs are doubled; cross magnitude > 2*area
    return n if lo>0 and lo*lo>16*min_area*min_area*D**4*dot(n,n) else None

def gap_axis(a0,a1,b0,b1,n,D,margin):
    nn=dot(n,n)
    if not nn:return False
    lo=min(min(map(lambda x:dot(x,n),b))-max(map(lambda x:dot(x,n),a)) for a,b in ((a0,b0),(a1,b1)))
    hi=min(min(map(lambda x:dot(x,n),a))-max(map(lambda x:dot(x,n),b)) for a,b in ((a0,b0),(a1,b1)))
    g=max(lo,hi)
    return g>0 and g*g>=margin*margin*D*D*nn

def separate(a0,a1,b0,b1,D,margin):
    for n in axis_candidates([add(a,b) for a,b in zip(a0,a1)],[add(a,b) for a,b in zip(b0,b1)]):
        if gap_axis(a0,a1,b0,b1,n,D,margin):return n
    return False

def separator(dirs):
    # Maximize normalized minimum sign margin over a bounded candidate normal.
    # The LP is a heuristic only: exact integer predicates validate every sign.
    import numpy as np
    from scipy.optimize import linprog
    try: mat=np.asarray(dirs,dtype=float); lens=np.linalg.norm(mat,axis=1)
    except (OverflowError,ValueError,FloatingPointError): return None
    if (lens==0).any() or not np.isfinite(lens).all():return None
    mat/=lens[:,None]
    try: sol=linprog([0,0,0,-1],A_ub=np.c_[-mat,np.ones(len(mat))],b_ub=np.zeros(len(mat)),bounds=[(-1,1)]*3+[(None,None)],method='highs')
    except (ValueError,RuntimeError,OverflowError): return None
    if not sol.success or sol.x[3]<=0:return None
    return tuple(int(round(x*10**9)) for x in sol.x[:3])

def adjacent(p,q,fa,fb,shared):
    # Fixed separator through shared vertex, or moving plane containing shared edge.
    s=shared[0]; a=[i for i in fa if i not in shared]; b=[i for i in fb if i not in shared]
    ar=[[sub(v[i],v[s]) for i in a] for v in (p,q)]; br=[[sub(v[i],v[s]) for i in b] for v in (p,q)]
    am=[add(x,y) for x,y in zip(*ar)]; bm=[add(x,y) for x,y in zip(*br)]
    if len(shared)==1:
        # Find candidate separator using an LP; only exact endpoint inequalities authorize acceptance.
        dirs=ar[0]+ar[1]+[mul(x,-1) for end in br for x in end]
        n=separator(dirs)
        return n if n is not None and all(dot(n,x)>0 for end in ar for x in end) and all(dot(n,x)<0 for end in br for x in end) else None
    if len(shared)==2:
        e0,e1=(sub(v[shared[1]],v[s]) for v in (p,q))
        # Bernstein coefficient vectors for cross(edge, opposite).
        def coeff(r): return [mul(cross(e0,r[0][0]),2),add(cross(e0,r[1][0]),cross(e1,r[0][0])),mul(cross(e1,r[1][0]),2)]
        aa,bb=coeff(ar),coeff(br)
        h=separator(aa+[mul(x,-1) for x in bb])
        return h if h is not None and all(dot(x,h)>0 for x in aa) and all(dot(x,h)<0 for x in bb) else None
    return False

def validate(p,q,faces):
    if len(p)!=len(q) or not p or not faces:return 'bad shape'
    if any(len(v)!=3 or any(not isinstance(x,Integral) for x in v) for v in p+q):return 'noninteger coordinate'
    if any(len(f)!=3 or any(not isinstance(i,Integral) or i<0 or i>=len(p) for i in f) or len(set(f))!=3 for f in faces):return 'bad face'
    if len(set(tuple(sorted(f)) for f in faces))!=len(faces):return 'duplicate face'
    counts=Counter(tuple(sorted(e)) for f in faces for e in combinations(f,2))
    if max(counts.values())>2:return 'nonmanifold edge'
    return None

def certify(p,q,faces,margin=3010,depth=16,budget=4096,min_area=1,emit_proof=False):
    p=[tuple(map(int,v)) if all(isinstance(x,Integral) for x in v) else tuple(v) for v in p];q=[tuple(map(int,v)) if all(isinstance(x,Integral) for x in v) else tuple(v) for v in q]
    error=validate(p,q,faces)
    if error:return dict(status='INVALID',prefix=0,reason=error,intervals=0)
    if any(not isinstance(x,Integral) or x<0 for x in (margin,depth,budget,min_area)):raise ValueError('invalid protocol')
    D=2**depth; velocities=[sub(b,a) for a,b in zip(p,q)]; pairs=[(i,j,sorted(set(faces[i])&set(faces[j]))) for i,j in combinations(range(len(faces)),2)]
    cache={}; stats=Counter(); blocker=None; proof=[]
    def at(t):
        if t not in cache:cache[t]=[add(mul(a,D),mul(v,t)) for a,v in zip(p,velocities)]
        return cache[t]
    def check(l,r,record=False):
        P,Q=at(l),at(r); aa=[[P[k] for k in f] for f in faces];bb=[[Q[k] for k in f] for f in faces]
        areas=[]; witnesses=[]
        for i,(a,b) in enumerate(zip(aa,bb)):
            n=area_ok(a,b,D,min_area)
            if not n:return ('area',i)
            areas.append(n)
        for i,j,s in pairs:
            if s:
                n=adjacent(P,Q,faces[i],faces[j],s)
                if not n:return ('adjacency',i,j)
            else:
                n=separate(aa[i],bb[i],aa[j],bb[j],D,margin)
                if not n:return ('separation',i,j)
            witnesses.append(n)
        if record and emit_proof:proof.append({'l':l,'r':r,'areas':areas,'pairs':witnesses})
        return None
    def walk(l,r):
        nonlocal blocker
        if stats['intervals']>=budget: blocker=('budget',); return l
        stats['intervals']+=1
        fail=check(l,r,True)
        if fail is None:stats['certified_intervals']+=1;return r
        if r-l<=1: blocker=fail;return l
        m=(l+r)//2; end=walk(l,m)
        return walk(m,r) if end==m else end
    # Initial configuration must be certified, including all topology pairs.
    initial=check(0,0)
    if initial:return dict(status='BLOCKED_INITIAL',prefix=0,reason=initial,intervals=0)
    end=walk(0,D)
    result=dict(status='CERTIFIED' if end==D else 'BLOCKED_UNCERTIFIED',prefix=end/D,prefix_numerator=end,denominator=D,reason=blocker,intervals=stats['intervals'],certified_intervals=stats['certified_intervals'])
    if emit_proof:result['proof']=proof
    return result
