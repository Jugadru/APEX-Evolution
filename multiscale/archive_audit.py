"""Reaudit the preserved PR58 archive, without changing geometry or gates."""
import sys,json,zipfile,hashlib
from fractions import Fraction as F
from pathlib import Path
from multiscale.certify import differential
from continuous.tess import certify_vertices

def run(archive):
    with zipfile.ZipFile(archive) as z:
        manifest=z.read('MANIFEST.sha256').decode().splitlines()
        for line in manifest:
            h,n=line.split(maxsplit=1);assert hashlib.sha256(z.read(n.lstrip('*'))).hexdigest()==h
        assert z.testzip() is None
        tasks=json.loads(z.read('revision/tess.json'));rows=[]
        for t in tasks:
            k=t['id'];n=json.loads(z.read('revision/'+k+'/native.json'))[k+'-coarse'];u,v=t['dims']['coarse'];c=certify_vertices(n['vertices'],u,v,t['amplitude']);r=differential(n,u,v,t['amplitude'])
            rows.append(dict(id=k,exact_prior=c['exact'],prior_pass=F(c['exact'])<=F(1,10000),**r))
        return dict(manifest=len(manifest),rows=rows)
if __name__=='__main__':print(json.dumps(run(Path(sys.argv[1])),indent=2))
