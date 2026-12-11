"""Exact conditional analytic position/normal difference, not a data-only certificate."""
from fractions import Fraction as F
from itertools import permutations
import json,sys
from pathlib import Path

def certify(r,terms):
    if len(r['kinds'])!=len(terms):return None
    c=list(map(F,r['coeff']));pos0=abs(c[0]-F(.7))+sum(abs(t) for t in c[1:6]);grad0=abs(c[1])+abs(c[2])+2*(abs(c[3])+abs(c[4])+abs(c[5]));bounds=[]
    for order in permutations(terms):
        if any(k!=t[0] for k,t in zip(r['kinds'],order)):continue
        pos,grad=pos0,grad0
        for k,q,a,(_,t,amp) in zip(r['kinds'],r['params'],c[6:],order):
            q,t=list(map(F,q)),list(map(F,t));amp=F(amp);m=min(q[2:]+t[2:]);p=max(k,1);L=2*p/m;D=sum(abs(x-y) for x,y in zip(q,t));pos+=abs(a-amp)+abs(amp)*L*D
            # Each spatial derivative is bounded by L. All its partials with
            # respect to centers/widths are bounded by 100*p^2/m^2:
            # compact: |normalized coordinate|<=1 on support, direct chain rule;
            # Gaussian: |z|^j exp(-z^2)<=j!, j<=3, and product separability.
            grad+=2*(abs(a-amp)*L+abs(amp)*100*p*p/m**2*D)
        bounds.append((pos,grad))
    if not bounds:return None
    pos,grad=min(bounds,key=lambda p:p[0]+p[1]);return dict(position_exact=str(pos),gradient_l1_exact=str(grad),position=float(pos),gradient_l1=float(grad),position_pass=pos<=F(1,10000),angular_pass=grad<=F(1745,100000))

def run(root):
    rows=json.loads((root/'math.json').read_text());out=[]
    for r in rows:
        out.append(dict(id=r['id'],models={k:certify(r[k],r['terms']) for k in ('random','active','baseline','candidate') if k in r}))
    (root/'conditional.json').write_text(json.dumps(out,indent=2))
if __name__=='__main__':run(Path(sys.argv[1]))
