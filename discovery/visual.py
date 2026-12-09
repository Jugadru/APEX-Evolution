"""Compare actual Cycles masks and native ray-cast depth/normals; keep oblique reserved."""
import json,sys,math
from pathlib import Path
import numpy as np
from PIL import Image
from discovery.audit import audit
from discovery.fit import P
from discovery.fixtures import fixtures

def mask(p):
    with Image.open(p) as im:return np.asarray(im.convert('RGBA'))[:,:,3]>=128
def compare(root,key,ref,a,b,view):
    x,y=mask(root/(key+'-'+view+'.png')),mask(root/(ref+'-'+view+'.png'));union=(x|y).sum();iou=float((x&y).sum()/union) if union else 0.
    x,y=a['views'][view],b['views'][view]; pairs=[(p,q) for p,q in zip(x,y) if p is not None and q is not None];u=sum(p is not None or q is not None for p,q in zip(x,y));
    if not pairs:return dict(iou=iou,ray_iou=0.,depth_max=1e9,normal_p95_deg=180.,common=0)
    p,q=np.asarray(pairs).transpose(1,0,2);angle=np.degrees(np.arccos(np.clip(np.sum(p[:,1:]*q[:,1:],axis=1)/(np.linalg.norm(p[:,1:],axis=1)*np.linalg.norm(q[:,1:],axis=1)),-1,1)))
    return dict(iou=iou,ray_iou=len(pairs)/u,depth_max=float(max(abs(p[:,0]-q[:,0]))),normal_p95_deg=float(np.percentile(angle,95)),common=len(pairs))
def visual_pass(v):return all(x['iou']>=P['silhouette'] and x['ray_iou']>=P['silhouette'] and x['depth_max']<=P['depth_max'] and x['normal_p95_deg']<=P['normal_p95_deg'] for x in v.values())
def run(root):
    native=json.loads((root/'native.json').read_text());report=json.loads((root/'math.json').read_text());records={r['id']:r for r in report['records']};results=[]
    for t in fixtures():
        if t['split'] in ('train','validation'):continue
        ref=t['id']+'-reference';row=dict(id=t['id'],split=t['split']);r=records[t['id']]
        row['reference']=audit(t,native[ref],None)
        for mode in ('baseline','adaptive'):
            key=t['id']+'-'+mode;model=r['policies']['memory']['model'] if mode=='adaptive' else None
            # For baseline, mathematical audit retains fitted dense error and C2 from the math stage.
            q=audit(t,native[key],model);q['pass_geometry']=q['pass_geometry'] and (r['baseline']['pass_geometry'] if mode=='baseline' else True)
            v={name:compare(root,key,ref,native[key],native[ref],name) for name in ('side','front','oblique')};row[mode]=dict(qa=q,views=v,pass_new=bool(q['pass_geometry'] and visual_pass(v)),pass_legacy=bool(q.get('legacy_pass',True) and q['pass_geometry'] and visual_pass(v)))
        # Select only on side/front. Reserved oblique is evaluated afterwards.
        for signal in ('silhouette','multimodal'):
            def score(mode):
                vs=[row[mode]['views'][v] for v in ('side','front')]
                return sum((1-x['iou'])+(x['depth_max']+x['normal_p95_deg']/180 if signal=='multimodal' else 0) for x in vs)
            row[signal+'_selection']=min(('baseline','adaptive'),key=score)
        results.append(row)
    out=dict(runtime=json.loads((root/'runtime.json').read_text()),rows=results);(root/'visual.json').write_text(json.dumps(out,indent=2));return out
if __name__=='__main__':run(Path(sys.argv[1]))
