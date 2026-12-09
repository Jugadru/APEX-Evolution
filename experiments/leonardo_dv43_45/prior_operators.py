import numpy as np, scipy.sparse as sp, trimesh
from scipy.sparse.linalg import spsolve
from scipy.spatial import cKDTree
import matplotlib.tri as mtri

def norm(a):return a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-30)

def grid(n,m):
 u,v=np.meshgrid(np.linspace(0,1,n),np.linspace(0,1,m),indexing='ij'); return np.stack([u,v],-1).reshape(-1,2)

def faces(n,m):
 q=np.array([[i*m+j,(i+1)*m+j,(i+1)*m+j+1,i*m+j+1] for i in range(n-1) for j in range(m-1)])
 return q,np.concatenate([q[:,[0,1,2]],q[:,[0,2,3]]])

def harmonic(x,f,corners):
 edges=np.sort(np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),axis=1); e,c=np.unique(edges,axis=0,return_counts=True); b=e[c==1]; adj={}
 for a,z in b: adj.setdefault(a,[]).append(z);adj.setdefault(z,[]).append(a)
 assert all(len(v)==2 for v in adj.values()); ring=[corners[0]]; prev=-1
 while True:
  nxt=next(k for k in adj[ring[-1]] if k!=prev)
  if nxt==ring[0]:break
  prev=ring[-1];ring.append(nxt)
 if ring.index(corners[1])>ring.index(corners[3]):ring=[ring[0]]+ring[:0:-1]
 ring=np.array(ring); idx=[int(np.where(ring==c)[0][0]) for c in corners]+[len(ring)]; assert idx==sorted(idx)
 square=np.array([[0,0],[1,0],[1,1],[0,1],[0,0]]); uv=np.zeros((len(x),2))
 for j in range(4):
  ids=np.r_[ring[idx[j]:idx[j+1]],corners[(j+1)%4]]; dist=np.r_[0,np.cumsum(np.linalg.norm(np.diff(x[ids],axis=0),axis=1))]; uv[ids]=square[j]+dist[:,None]/dist[-1]*(square[j+1]-square[j])
 a=np.r_[e[:,0],e[:,1]];z=np.r_[e[:,1],e[:,0]]; A=sp.csr_matrix((np.ones(len(a)),(a,z)),shape=(len(x),len(x)));L=sp.diags(np.asarray(A.sum(1)).ravel())-A; free=np.setdiff1d(np.arange(len(x)),ring);uv[free]=spsolve(L[free][:,free],-L[free][:,ring]@uv[ring]);return uv

def invert(x,f,uv,query):
 tri=mtri.Triangulation(uv[:,0],uv[:,1],f); ids=tri.get_trifinder()(query[:,0],query[:,1]); missing=ids<0
 if missing.any(): # only roundoff on square boundary; locate at tiny inward displacement
  ids[missing]=tri.get_trifinder()(*np.clip(query[missing],1e-10,1-1e-10).T)
 assert np.all(ids>=0)
 t=uv[f[ids]]; mat=np.stack([t[:,1]-t[:,0],t[:,2]-t[:,0]],-1); w=np.linalg.solve(mat,(query-t[:,0])[...,None])[...,0]; return x[f[ids,0]]*(1-w.sum(1))[:,None]+x[f[ids,1]]*w[:,0,None]+x[f[ids,2]]*w[:,1,None]

def closest(pts,verts,fs):
 tri=verts[fs]; n=norm(np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])); ds=[];ns=[]
 for pp in np.array_split(pts,max(1,(len(pts)+15)//16)):
  t=np.tile(tri,(len(pp),1,1));p=np.repeat(pp,len(tri),axis=0); q=trimesh.triangles.closest_point(t,p);d=np.linalg.norm(q-p,axis=1).reshape(len(pp),len(tri));ix=d.argmin(1);ds.extend(d[np.arange(len(pp)),ix]);ns.extend(n[ix])
 return np.array(ds),np.array(ns)

def predict(xy,z,xyq,neighbors,excluded=None):
 tree=cKDTree(xy); kk=min(len(xy),neighbors+1+(0 if excluded is None else int(excluded.sum()))); _,ids=tree.query(xyq,k=kk);pred=[]
 for i,ii in enumerate(ids):
  ii=np.atleast_1d(ii);ii=ii[np.linalg.norm(xy[ii]-xyq[i],axis=1)>1e-10]
  if excluded is not None:ii=ii[~excluded[ii]]
  ii=ii[:neighbors];p=xy[ii]-xyq[i];scale=max(np.linalg.norm(p,axis=1).max(),1e-9);u,v=(p/scale).T;A=np.c_[np.ones(len(ii)),u,v,u*u,u*v,v*v];w=np.ones(len(ii));
  for _ in range(6):
   c=np.linalg.lstsq(A*w[:,None],z[ii]*w,rcond=None)[0];err=z[ii]-A@c;med=np.median(err);mad=max(1e-5,1.4826*np.median(np.abs(err-med)));w=np.sqrt(np.minimum(1,1.5*mad/np.maximum(np.abs(err-med),1e-12)))
  pred.append(c[0])
 return np.array(pred)
