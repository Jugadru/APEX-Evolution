import json,sys
from pathlib import Path
from multiscale.certify import differential
from multiscale.angular import certify
from discovery.visual import compare,visual_pass
p=Path(sys.argv[1]);t=json.loads((p/'tess.json').read_text())[0];k=t['id'];d=p/k;n=json.loads((d/'native.json').read_text());a=n[k+'-coarse'];r=n[k+'-reference'];v={x:compare(d,k+'-coarse',k+'-reference',a,r,x) for x in ('side','front','oblique')};c=differential(a,*t['dims']['coarse'],t['amplitude']);q=certify(a,*t['dims']['coarse'],t['amplitude']);print(json.dumps(dict(id=k,views=v,global_certificate=c,local_angular=q,passed=bool(c['dual_pass'] and q['angular_pass'] and c['triangles']<262144 and visual_pass(v))),indent=2))
