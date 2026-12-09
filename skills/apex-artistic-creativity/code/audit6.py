import numpy as np, trimesh, json, time, collections, itertools, sys, zipfile
from scipy.spatial import cKDTree
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
# Same narrow phase and tolerance as C3/C4. Broad phase uses bounding spheres of AABBs.
def sat_pairs(tri,pairs,eps=1e-9):
 hits=[]
 for start in range(0,len(pairs),4096):
  p=pairs[start:start+4096];a=tri[p[:,0]];b=tri[p[:,1]];e=np.roll(a,-1,axis=1)-a;f=np.roll(b,-1,axis=1)-b
  na=np.cross(e[:,0],e[:,1]);nb=np.cross(f[:,0],f[:,1]);axes=[na[:,None],nb[:,None],np.cross(e[:,:,None,:],f[:,None,:,:]).reshape(-1,9,3),np.cross(na[:,None,:],e),np.cross(nb[:,None,:],f)]
  ax=np.concatenate(axes,axis=1);l=np.linalg.norm(ax,axis=-1);valid=l>1e-14;ax=ax/np.where(valid,l,1)[...,None]
  pa=np.einsum('nki,nji->nkj',ax,a);pb=np.einsum('nki,nji->nkj',ax,b)
  sep=((pa.max(2)<pb.min(2)-eps)|(pb.max(2)<pa.min(2)-eps))&valid
  hits.extend(p[~sep.any(1)].tolist())
 return hits

def collisions(m):
 t=(m.triangles-m.vertices.min(0))/np.ptp(m.vertices,axis=0).max();lo=t.min(1);hi=t.max(1);ctr=(lo+hi)*.5;r=np.linalg.norm((hi-lo)*.5,axis=1);tree=cKDTree(ctr);hits=[];cand=0
 # chunk queries, per triangle conservative radius, avoids huge global allocation
 for start in range(0,len(t),2048):
  ids=np.arange(start,min(start+2048,len(t)));nn=tree.query_ball_point(ctr[ids],r[ids]+r.max()+2e-9)
  a=np.repeat(ids,[len(x) for x in nn]);b=np.concatenate(nn).astype(int);mask=a<b;a,b=a[mask],b[mask]
  mask=np.all((lo[a]<=hi[b]+1e-10)&(lo[b]<=hi[a]+1e-10),axis=1);a,b=a[mask],b[mask]
  mask=~(m.faces[a,:,None]==m.faces[b,None,:]).any((1,2));a,b=a[mask],b[mask];cand+=len(a);hits.extend(sat_pairs(t,np.column_stack((a,b))))
 return dict(candidate_pairs=cand,nonadjacent_contacts=len(hits),examples=sorted(hits)[:10])
def links(m):
 # vectorized link degree; connectedness via local adjacency per vertex
 adj=[[] for _ in m.vertices]
 for a,b,c in m.faces:
  adj[a].append((b,c));adj[b].append((c,a));adj[c].append((a,b))
 bad=0
 for es in adj:
  g=collections.defaultdict(set)
  for a,b in es:g[a].add(b);g[b].add(a)
  if not g:bad+=1;continue
  deg=[len(x) for x in g.values()];todo=[next(iter(g))];seen=set(todo)
  while todo:
   for x in g[todo.pop()]-seen:seen.add(x);todo.append(x)
  bad+=int(len(seen)!=len(g) or max(deg)>2 or sum(x==1 for x in deg) not in [0,2])
 return bad

def audit(m,contacts=True):
 e=np.bincount(m.edges_unique_inverse);r=dict(vertices=len(m.vertices),triangles=len(m.faces),finite=bool(np.isfinite(m.vertices).all()),tiny=int((m.area_faces<1e-10).sum()),boundary=int((e==1).sum()),nonmanifold=int((e>2).sum()),winding=bool(m.is_winding_consistent),euler=int(m.euler_number),components=int(trimesh.graph.connected_component_labels(m.face_adjacency,node_count=len(m.faces)).max()+1),volume=float(m.volume) if m.is_watertight else None,bad_vertex_links=links(m));
 if contacts:r.update(collisions(m))
 return r
if __name__=='__main__':
 mode=sys.argv[1];base=Path(sys.argv[2]);out=ROOT/'evidence'/f'{mode}.json';R=json.loads(out.read_text()) if out.exists() else {}
 if mode=='legacy':
  old=json.loads((base/'results/audit.json').read_text());prior=json.loads(Path(sys.argv[3]).read_text());names=[k for k,v in old.items() if 'nonadjacent_contacts' not in v and k not in prior];paths=[base/'meshes'/f'{n}.obj' for n in names]
 else: paths=sorted(base.glob('*.obj'))
 for p in paths:
  if p.stem in R:continue
  t=time.perf_counter();m=trimesh.load(p,force='mesh',process=False);r=audit(m);r['seconds']=time.perf_counter()-t;R[p.stem]=r;out.write_text(json.dumps(R,indent=2));print(p.stem,r,flush=True)
