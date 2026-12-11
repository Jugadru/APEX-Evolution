"""Independent replay of prior exact certificate on all revised native candidates."""
from fractions import Fraction as F
import json,sys
from pathlib import Path
from continuous.tess import certify_vertices

def run(root,previous):
    rows=[]
    for r in json.loads((root/'tess.json').read_text()):
        k=r['id'];p=root/k;n=json.loads((p/'native.json').read_text());c=certify_vertices(n[k+'-coarse']['vertices'],*r['dims']['coarse'],r['amplitude']);exact=F(c['exact']);old=previous/k/'native.json';equal=None if not old.exists() else json.loads(old.read_text())[k+'-reference']==n[k+'-reference'];rows.append(dict(id=k,exact=str(exact),upper=float(exact),pass_prior=bool(c['pass_bound'] and exact<=F(1,10000)),reference_equal=equal))
    return rows
if __name__=='__main__':print(json.dumps(run(Path(sys.argv[1]),Path(sys.argv[2])),indent=2))
