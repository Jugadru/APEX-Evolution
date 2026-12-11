"""Exact selected first-hit audit on native nonuniform graph lattices."""
from fractions import Fraction as F
import json,sys,math
from pathlib import Path
from continuous.ray_exact import first

def run(root):
    rows=[]
    for task in json.loads((root/'tess.json').read_text()):
        key=task['id'];p=root/key;n=json.loads((p/'native.json').read_text());c=json.loads((p/'ray_capture.json').read_text());ds=c['diagonals']
        for r in c['rays']:
            label=r['label'];o,d=r['origin'],r['direction'];t,a,ca=first(n[key+'-'+label],ds[label],o,d,task['dims'][label][1]);s,b,cb=first(n[key+'-reference'],ds['reference'],o,d,129);norm=sum(F(x)**2 for x in d);q=(t-s)**2*norm if t is not None and s is not None else None;rows.append(dict(id=key,**r,tested=a+b,coplanar=ca or cb,exact_squared=str(q),depth=None if q is None else math.sqrt(float(q)),pass_exact=bool(q is not None and not ca and not cb and q<=F(1,1000)**2)))
    (root/'rays.json').write_text(json.dumps(rows,indent=2))
if __name__=='__main__':run(Path(sys.argv[1]))
