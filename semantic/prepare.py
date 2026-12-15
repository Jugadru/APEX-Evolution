"""Prepare rational fixtures and persist all controls without selecting by outcomes."""
import json,sys
from pathlib import Path
from semantic.certificate import fixtures,occlusion,rays

def run(root,seeds):
    root.mkdir(exist_ok=False);r,m=fixtures(seeds['cert']);(root/'tasks.json').write_text(json.dumps(r));(root/'input_meshes.json').write_text(json.dumps(m));(root/'occlusion.json').write_text(json.dumps(occlusion(seeds['occlusion']),indent=2));(root/'rays.json').write_text(json.dumps(rays(seeds['rays']),indent=2))
if __name__=='__main__':run(Path(sys.argv[1]),json.load(open(sys.argv[2])))
