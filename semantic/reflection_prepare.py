"""Diagnostic dense patches for native directional reflection; no historical gate replacement."""
import json,sys
from pathlib import Path
from discovery.fit import grid
from semantic.study import truth,predict
import numpy as np

def run(src,out):
    out.mkdir();u,v=grid(97,97);n=97;faces=[[i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1] for i in range(n-1) for j in range(n-1)];m={}
    rows=json.loads((src/'math.json').read_text())
    for r in rows[1:4]:
        for k in ('reference','radial','semantic-active'):
            z=truth(r['terms'],u,v) if k=='reference' else predict(r[k],u,v);m[r['id']+'-'+k]=dict(vertices=np.column_stack([2*u-1,1.2*v-.6,z]).tolist(),faces=faces)
    (out/'input_meshes.json').write_text(json.dumps(m,separators=(',',':')))
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
