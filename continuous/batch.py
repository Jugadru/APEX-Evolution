"""Resource-bounded replay of the unchanged Blender adapter; no geometry changes."""
import json,sys,shutil
from pathlib import Path

def split(root,b):
    data=json.loads((root/'input_meshes.json').read_text());b.mkdir(exist_ok=False)
    for i,r in enumerate(json.loads((root/'tess.json').read_text())):
        d=b/str(i);d.mkdir();(d/'input_meshes.json').write_text(json.dumps({k:v for k,v in data.items() if k.startswith(r['id']+'-')},separators=(',',':')))
    d=b/'waves';d.mkdir();(d/'input_meshes.json').write_text(json.dumps({k:v for k,v in data.items() if not k.startswith(('reg-seam','fresh-seam'))},separators=(',',':')))
def join(root,b):
    data={};rt=[]
    for d in sorted(b.iterdir()):
        n=json.loads((d/'native.json').read_text());assert not set(n)&set(data);data.update(n);rt.append(json.loads((d/'runtime.json').read_text()))
        for f in d.glob('*.png'):shutil.copyfile(f,root/f.name)
    assert set(data)==set(json.loads((root/'input_meshes.json').read_text()))
    (root/'native.json').write_text(json.dumps(data,separators=(',',':')));(root/'runtime.json').write_text(json.dumps(dict(blender=rt[0]['blender'],build_hash=rt[0]['build_hash'],**{k:sum(x[k] for x in rt) for k in ['seconds','models','renders','rays']},batches=rt)))
if __name__=='__main__':
    (split if sys.argv[1]=='split' else join)(Path(sys.argv[2]),Path(sys.argv[3]))
