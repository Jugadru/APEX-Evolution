"""Supplemental native and exact stencil audits, no candidate retuning."""
import json,sys
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from structural.study import phi
from certified.oracle import expneg
from freeform.oracle import weights,certificate
from discovery.visual import compare,visual_pass
from discovery.audit import audit

def witness(terms):
    # Search for a large historical stencil response, then verify the chosen
    # sample locations independently using rational compact values/exp intervals.
    s=sorted(set([F(1,3),F(2,3)]+[F(j,16) for j in range(1,16)]));best=(-1,None)
    for h,n,cross in [(F(1,1000),7,[F(1,10),F(1,2),F(9,10)]),(F(1,2000),7,[F(1,10),F(1,2),F(9,10)]),(F(1,2000),6,[F(j,8) for j in range(9)])]:
        for d in range(3):
            w=weights([F(i) for i in range(1,n+1)],d);wf=np.array(list(map(float,w)))
            for axis in (0,1):
                for k in s:
                    for c in cross:
                        t=float(k)+float(h)*np.r_[np.arange(1,n+1),-np.arange(1,n+1)];v=np.full(2*n,float(c));u,v=(t,v) if axis==0 else (v,t);z=.7+sum(a*phi(u,v,q,j) for j,q,a in terms);value=abs(wf@(z[:n]-(-1)**d*z[n:])/float(h)**d)
                        if value>best[0]:best=(value,(h,n,d,w,axis,k,c))
    h,n,d,w,axis,k,c=best[1];lo=hi=F(0)
    for sign in (1,-1):
        for i,a in enumerate(w,1):
            u,v=(k+sign*i*h,c) if axis==0 else (c,k+sign*i*h);l=r=F(.7)
            for j,q,b in terms:
                x,y,s,t=map(F,q);b=F(b);z=((u-x)/s)**2+((v-y)/t)**2;L,H=expneg(z) if j==0 else (max(1-z,0)**j,)*2;l+=min(b*L,b*H);r+=max(b*L,b*H)
            a*=sign**(d+1)/h**d;lo+=min(a*l,a*r);hi+=max(a*l,a*r)
    lower=max(lo,-hi,F(0));return dict(axis=axis,seam=str(k),cross=str(c),h=str(h),nodes=n,derivative=d,lo=str(lo),hi=str(hi),lower=float(lower),upper=float(max(abs(lo),abs(hi))),fails=lower>F(3,1000))

def run(root):
    rows=json.loads((root/'math.json').read_text());n=json.loads((root/'native.json').read_text());out=[];dummy=dict(family='gaussian',params=[1]*5)
    for r in rows:
        k=r['id'];ref=k+'-reference';o=dict(id=k,reference_witness=witness(r['terms']))
        for label in ('random','active') if 'active' in r else ('baseline','candidate'):
            m=k+'-'+label;a=audit(dummy,n[m],None);e=float(np.max(abs(np.asarray(n[m]['vertices'])-np.asarray(n[ref]['vertices']))));v={x:compare(root,m,ref,n[m],n[ref],x) for x in ('side','front','oblique')};o[label]=dict(vertex_error=e,views=v,topology=bool(a['manifold'] and not a['degenerate'] and a['volume']>0 and a['clearance']>0),passed=bool(r[label]['passed'] and e<=1e-4 and a['manifold'] and not a['degenerate'] and a['volume']>0 and a['clearance']>0 and visual_pass(v)))
        out.append(o)
    (root/'visual.json').write_text(json.dumps(out,indent=2));(root/'historic-sine.json').write_text(json.dumps(certificate(),indent=2))
if __name__=='__main__':run(Path(sys.argv[1]))
