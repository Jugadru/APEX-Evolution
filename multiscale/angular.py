"""Supplemental angular certificate: tighter strip derivative bounds, no mesh edits."""
from fractions import Fraction as F
from math import sqrt
from pathlib import Path
import json,zipfile,sys
import numpy as np
from certified.oracle import expneg
from continuous.tess import certify_vertices
from multiscale.certify import ANGLE

def bounds(l,r,a,axis):
    s,t=F(7,20),F(2,5);c,w=(F(3,20),s) if axis==0 else (F(1,10),t)
    p,q=(l-c)/w,(r-c)/w;lo=0 if p<=0<=q else min(p*p,q*q);hi=max(p*p,q*q);E=expneg(F(lo))[1]
    pure=a*min(F(2),max(abs(4*lo-2),abs(4*hi-2))*E)/w**2
    cross=2*a*min(F(1,2),max(abs(p),abs(q))*E)/(s*t)
    if axis==0:pure+=F(18,100)*max(r,0)
    return pure,cross

def certify(n,nu,nv,amp):
    a=F(float(amp));p=np.asarray(n['vertices']).reshape(nu,nv,3);old=certify_vertices(n['vertices'],nu,nv,amp);e=F(old['vertex_bound']);vals=[]
    for axis,z in enumerate((p[:,0,0],p[0,:,1])):
        z=[F(float(x)) for x in z];terms=[]
        for l,r in zip(z[:-1],z[1:]):
            pure,cross=bounds(l,r,a,axis);h=r-l;terms.append((pure*h/2+2*e/h,cross*h))
        vals.append(tuple(max(t[i] for t in terms) for i in (0,1)))
    ex=vals[0][0]+vals[1][1];ey=vals[1][0]+vals[0][1];q=ex*ex+ey*ey
    return dict(angular_squared=str(q),angular_deg=sqrt(float(q))*180/np.pi,angular_pass=q<=ANGLE**2,prior_pass=old['pass_bound'])

def audit(archive,root):
    rows=[]
    with zipfile.ZipFile(archive) as z:
        for t in json.loads(z.read('revision/tess.json')):
            k=t['id'];n=json.loads(z.read('revision/'+k+'/native.json'))[k+'-coarse']
            rows.append(dict(id=k,split='archive',**certify(n,*t['dims']['coarse'],t['amplitude'])))
    for t in json.loads((root/'tess.json').read_text()):
        k=t['id'];n=json.loads((root/k/'native.json').read_text())[k+'-coarse'];rows.append(dict(id=k,split='new',**certify(n,*t['dims']['coarse'],t['amplitude'])))
    return rows
if __name__=='__main__':print(json.dumps(audit(Path(sys.argv[1]),Path(sys.argv[2])),indent=2))
