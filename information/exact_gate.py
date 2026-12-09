"""Post-freeze exact rational decisions on native quantization cells.
No retuning: reuse saved buffers, compare squared rational norm bounds.
"""
from fractions import Fraction as F
from pathlib import Path
import json,sys
from information.xyz import rounding_cell,exact_value
from freeform.oracle import weights

def audit(vertices,c,stride,negative):
    w=weights([F(i) for i in range(1,5)],2);h=F(stride,32);gate=F(3,1000);upper=F(0);lower=F(0);contained=True
    for j in range(17):
        bounds=[]
        for k in range(3):
            lo=hi=F(0)
            for s in (-1,1):
                for i,a in enumerate(w,1):
                    x=vertices[(32+s*i*stride)*17+j][k];l,r=rounding_cell(x);u=s*i*h;y=exact_value(c,u,F(j,16))[k]
                    if negative and k==0 and u>0:y+=F(.02)*u*u
                    contained &= l<=y<=r;g=a*s/h**2;lo+=min(g*l,g*r);hi+=max(g*l,g*r)
            bounds.append(max(abs(lo),abs(hi)));lower=max(lower,lo,-hi)
        upper=max(upper,sum(x*x for x in bounds))
    return dict(contained=bool(contained),upper_squared=str(upper),lower_component=str(lower),pass_exact=bool(contained and upper<=gate*gate),reject_exact=bool(contained and lower>gate))

def run(root):
    data=json.loads((root/'native.json').read_text());rows=json.loads((root/'xyz.json').read_text());out=[]
    for r in rows:
        for name in ('adaptive','negative'):
            for stride in (1,4):out.append(dict(id=r['id'],name=name,stride=stride,**audit(data[r['id']+'-'+name]['vertices'],r['coeff'],stride,name=='negative')))
    return out
if __name__=='__main__':print(json.dumps(run(Path(sys.argv[1])),indent=2))
