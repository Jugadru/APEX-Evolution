import json,sys,numpy as np
from pathlib import Path
from adaptive.revision import generate
from spectral.metric import mesh
p=Path(sys.argv[1]);a=float(np.random.default_rng(int(sys.argv[2])).uniform(.08,.18));k='angular-reserve';d=p/k;d.mkdir();g,dims=generate(a);(d/'input_meshes.json').write_text(json.dumps({k+'-reference':mesh(a,0,0,513,129,'uniform'),k+'-coarse':g},separators=(',',':')));(p/'tess.json').write_text(json.dumps([dict(id=k,amplitude=a,dims={'reference':[513,129],'coarse':dims})]))
