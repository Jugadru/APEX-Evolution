"""Deterministic area quadrature; rotation/reflection/face permutation invariant within floating-point precision. Descriptor not injective."""
import numpy as np, trimesh, json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
def load(p):return trimesh.load(p,force='mesh',process=False)
def desc(m):
 t=m.triangles;w=np.repeat(m.area_faces/3,3);w/=w.sum()
 B=np.array([[2/3,1/6,1/6],[1/6,2/3,1/6],[1/6,1/6,2/3]])
 x=np.einsum('ij,njk->nik',B,t).reshape(-1,3);x-=np.sum(x*w[:,None],axis=0);x/=np.sqrt(np.sum(w*np.sum(x*x,axis=1)))
 rad=np.linalg.norm(x,axis=1);cov=(x*w[:,None]).T@x;eig=np.linalg.eigvalsh(cov);i=np.argsort(rad);q=np.interp(np.linspace(.01,.99,99),np.cumsum(w[i])-.5*w[i],rad[i]);m4=np.sum(w*rad**4);pair4=2*m4+2+4*np.sum(eig**2)
 return np.r_[q,eig,m4,pair4/8]
def dist(a,b):return float(np.sqrt(np.mean((a-b)**2)))
