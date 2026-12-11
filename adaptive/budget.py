"""Post-freeze execution cap: retain oversize candidates, run only reduction variants."""
import json,sys
from pathlib import Path

def split(root,out):
    out.mkdir(exist_ok=False);rows=json.loads((root/'tess.json').read_text());audit=[]
    for row in rows:
        key=row['id'];d=out/key;d.mkdir();all_data=json.loads((root/key/'input_meshes.json').read_text());keep={}
        for label,dims in row['dims'].items():
            k=key+'-'+label;count=2*len(all_data[k]['faces']);allowed=label in ('reference','prior') or count<262144;audit.append(dict(id=key,label=label,triangles=count,run=allowed));
            if allowed:keep[k]=all_data[k]
        row['dims']={label:dims for label,dims in row['dims'].items() if key+'-'+label in keep};(d/'input_meshes.json').write_text(json.dumps(keep,separators=(',',':')))
    (out/'tess.json').write_text(json.dumps(rows));(out/'budget.json').write_text(json.dumps(audit,indent=2))
if __name__=='__main__':split(Path(sys.argv[1]),Path(sys.argv[2]))
