"""Prior-weighted finite detection coverage; no hidden target values during design."""
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import csr_matrix
from discovery.fit import grid
from fractions import Fraction as F
import json,sys

def study(seed):
    rng=np.random.default_rng(seed);obs=np.vstack([np.column_stack(grid(13,9)),np.column_stack(grid(12,8,True))]);pool=np.column_stack(grid(101,101));tree=cKDTree(obs);dist=tree.query(pool)[0];rad=(.015,.025,.035);rows=[];cols=[];weights=[];offset=0
    for r in rad:
        centers=pool[(dist>=r)&(np.min(np.column_stack([pool,1-pool]),axis=1)>=r)];hits=cKDTree(pool).query_ball_point(centers,r*np.sqrt(1-(.0001/.002)**(1/3)));weights.extend([1/len(centers)]*len(centers))
        for j,ids in enumerate(hits):rows.extend(ids);cols.extend([offset+j]*len(ids))
        offset+=len(centers)
    C=csr_matrix((np.ones(len(rows)),(rows,cols)),shape=(len(pool),offset));left=np.asarray(weights);chosen=[];avail=np.ones(len(pool),bool)
    for _ in range(33):
        score=C@left;i=int(np.argmax(np.where(avail,score,-1)));chosen.append(i);avail[i]=False;left[C[i].indices]=0
    selected=pool[chosen];d=dist**2;far=[]
    for _ in range(33):
        i=int(np.argmax(d));far.append(pool[i]);d=np.minimum(d,np.sum((pool-pool[i])**2,axis=1))
    random=rng.uniform(0,1,(33,2));out=[]
    for r in rad:
        pts=rng.uniform(r,1-r,(3000,2));pts=pts[tree.query(pts)[0]>=r][:100]
        for p in pts:
            def peak(s):return float(max(.002*np.maximum(1-np.sum((s-p)**2,axis=1)/r**2,0)**3))
            out.append(dict(radius=r,random=peak(random),farthest=peak(np.asarray(far)),coverage=peak(selected),readings=246))
    full=np.vstack([obs,selected]);gap=cKDTree(full).query(pool)[0];i=int(np.argmax(np.minimum(gap,np.min(np.column_stack([pool,1-pool]),axis=1))));p=pool[i];radius=F(1,200);x,y=map(F,map(float,p));unseen=all((F(float(a))-x)**2+(F(float(b))-y)**2>=radius**2 for a,b in full)
    return dict(rows=out,sites=selected.tolist(),prior_uncovered_weight=float(left.sum()),witness=dict(center=p.tolist(),radius=float(radius),exact_no_support=unseen,peak=.002))
if __name__=='__main__':print(json.dumps(study(int(sys.argv[1])),indent=2))
