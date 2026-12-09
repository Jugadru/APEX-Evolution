"""Independent proof checker. Standard library only; does not import ccd.py.
Checks all certified intervals using Fraction and polynomial interpolation at 0,1/2,1.
"""
from fractions import Fraction as F
from itertools import combinations,product

def sub(x,y):return [a-b for a,b in zip(x,y)]
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def cross(x,y):return [x[(i+1)%3]*y[(i+2)%3]-x[(i+2)%3]*y[(i+1)%3] for i in range(3)]
def coeff(vals):return [vals[0],2*vals[1]-(vals[0]+vals[2])/2,vals[2]]
def verify(p,q,faces,result,margin=3010,min_area=1):
    if result['status'] in ('INVALID','BLOCKED_INITIAL'):return False # no certificate, no initial claim
    D=result['denominator']; end=result['prefix_numerator']; cursor=0
    if not 0<=end<=D or D<=0 or (result['status']=='CERTIFIED')!=(end==D):return False
    if result.get('prefix')!=end/D:return False
    if not p or len(p)!=len(q) or not faces or any(len(x)!=3 or any(type(v)!=int for v in x) for x in p+q):return False
    if any(len(t)!=3 or len(set(t))!=3 or any(type(i)!=int or not 0<=i<len(p) for i in t) for t in faces):return False
    if len({tuple(sorted(t)) for t in faces})!=len(faces):return False
    from collections import Counter
    if max(Counter(tuple(sorted(e)) for t in faces for e in combinations(t,2)).values())>2:return False
    pairs=list(combinations(range(len(faces)),2));proof=result['proof']
    for rec in proof:
        l,r=rec['l'],rec['r']
        if l!=cursor or not l<r<=end:return False
        if len(rec['areas'])!=len(faces) or len(rec['pairs'])!=len(pairs):return False
        T=[F(l,D),F(l+r,2*D),F(r,D)]
        V=[[[F(a)+(b-a)*t for a,b in zip(x,y)] for x,y in zip(p,q)] for t in T]
        for face,n in zip(faces,rec['areas']):
            if len(n)!=3 or any(type(a)!=int for a in n) or not dot(n,n):return False
            vals=[dot(cross(sub(v[face[1]],v[face[0]]),sub(v[face[2]],v[face[0]])),n) for v in V]
            low=min(coeff(vals))
            if low<=0 or low**2<=4*min_area**2*dot(n,n):return False
        for (i,j),n in zip(pairs,rec['pairs']):
            if len(n)!=3 or any(type(a)!=int for a in n) or not dot(n,n):return False
            a,b=faces[i],faces[j]; common=sorted(set(a)&set(b)); ar=[k for k in a if k not in common];br=[k for k in b if k not in common]
            if not common:
                vals=[dot(sub(v[y],v[x]),n) for v in (V[0],V[2]) for x,y in product(a,b)]
                low=max(min(vals),-max(vals))
                if low<=0 or low**2<margin**2*dot(n,n):return False
            elif len(common)==1:
                s=common[0];aa=[dot(sub(v[x],v[s]),n) for v in (V[0],V[2]) for x in ar];bb=[dot(sub(v[x],v[s]),n) for v in (V[0],V[2]) for x in br]
                if not (min(aa)>0 and max(bb)<0):return False
            elif len(common)==2:
                s,t=common
                aa=coeff([dot(cross(sub(v[t],v[s]),sub(v[ar[0]],v[s])),n) for v in V]);bb=coeff([dot(cross(sub(v[t],v[s]),sub(v[br[0]],v[s])),n) for v in V]);
                if not (min(aa)>0 and max(bb)<0):return False
            else:return False
        cursor=r
    return cursor==end
