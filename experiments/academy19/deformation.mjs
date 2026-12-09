function experiment(){
const protocol={grid:[9,4],iterations:600,weights:"uniform undirected triangulated grid",criteria:{anchorMax:1e-10,rigidEdgeMax:0.001,rigidRms:0.001,detailTransportMax:1e-12},rigidAngles:[30,65,100],bendAngles:[35,70,105],note:"Synthetic 2D planar ARAP, not general 3D anatomy. Baseline fixes differential coordinates in world frame, not rotation-aware Laplacian editing."};
const nx=9,ny=4,N=nx*ny, p=Array.from({length:N},(_,i)=>[i%nx/(nx-1),Math.floor(i/nx)*.12]);
const adj=Array.from({length:N},()=>[]), edges=[];
function edge(a,b){if(!adj[a].includes(b)){adj[a].push(b);adj[b].push(a);edges.push([a,b]);}}
for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){let k=j*nx+i;if(i+1<nx)edge(k,k+1);if(j+1<ny)edge(k,k+nx);if(i+1<nx&&j+1<ny){if((i+j)%2)edge(k+1,k+nx);else edge(k,k+nx+1);}}
const fixed=Array.from({length:N},(_,i)=>i).filter(i=>i%nx===0||i%nx===nx-1), free=Array.from({length:N},(_,i)=>i).filter(i=>!fixed.includes(i)), idx=new Map(free.map((i,k)=>[i,k]));
const A=free.map(i=>free.map(j=>i===j?adj[i].length:adj[i].includes(j)?-1:0));
function factor(A){const L=A.map(r=>r.map(()=>0));for(let i=0;i<A.length;i++)for(let j=0;j<=i;j++){let s=A[i][j];for(let k=0;k<j;k++)s-=L[i][k]*L[j][k];L[i][j]=i===j?Math.sqrt(s):s/L[j][j];}return L}
const L=factor(A);
function solve(b){let y=b.slice(),x=b.slice();for(let i=0;i<y.length;i++){for(let k=0;k<i;k++)y[i]-=L[i][k]*y[k];y[i]/=L[i][i];}for(let i=y.length-1;i>=0;i--){x[i]=y[i];for(let k=i+1;k<y.length;k++)x[i]-=L[k][i]*x[k];x[i]/=L[i][i];}return x}
function rotate(v,t){return [Math.cos(t)*v[0]-Math.sin(t)*v[1],Math.sin(t)*v[0]+Math.cos(t)*v[1]]}
const sub=(a,b)=>a.map((x,k)=>x-b[k]), norm=v=>Math.hypot(...v);
function global(rhs,target){let q=target.map(v=>v.slice());for(let d=0;d<2;d++){let b=free.map(i=>rhs[i][d]+adj[i].filter(j=>!idx.has(j)).reduce((s,j)=>s+target[j][d],0));let x=solve(b);free.forEach((i,k)=>q[i][d]=x[k]);}return q}
const delta=p.map((v,i)=>adj[i].reduce((s,j)=>s.map((x,k)=>x+v[k]-p[j][k]),[0,0]));
function local(q){return p.map((v,i)=>{let a=0,b=0;for(const j of adj[i]){let u=sub(v,p[j]),w=sub(q[i],q[j]);a+=u[0]*w[0]+u[1]*w[1];b+=u[0]*w[1]-u[1]*w[0]}return Math.atan2(b,a)})}
function energy(q){const t=local(q);return p.reduce((s,v,i)=>s+adj[i].reduce((z,j)=>z+norm(sub(sub(q[i],q[j]),rotate(sub(v,p[j]),t[i])))**2,0),0)}
function metrics(q,target){let e=edges.map(([i,j])=>Math.abs(norm(sub(q[i],q[j]))/norm(sub(p[i],p[j]))-1));return {anchorMax:Math.max(...fixed.map(i=>norm(sub(q[i],target[i])))),freeRms:Math.sqrt(free.reduce((s,i)=>s+norm(sub(q[i],target[i]))**2,0)/free.length),edgeMax:Math.max(...e),edgeRms:Math.sqrt(e.reduce((s,x)=>s+x*x,0)/e.length),energy:energy(q)}}
const cases=[];
for(const type of ["rigid","bend"])for(const deg of type==="rigid"?protocol.rigidAngles:protocol.bendAngles){let t=deg*Math.PI/180;const target=p.map(([x,y])=>type==="rigid"?rotate([x,y],t).map((a,k)=>a+[.25,-.1][k]):[(1/t-y)*Math.sin(t*x),1/t-(1/t-y)*Math.cos(t*x)]);let baseline=global(delta,target),q=baseline.map(v=>v.slice()),prev=energy(q),increases=0;for(let it=0;it<protocol.iterations;it++){let r=local(q),rhs=p.map((v,i)=>adj[i].reduce((s,j)=>{const d=sub(v,p[j]),a=rotate(d,r[i]),b=rotate(d,r[j]);return s.map((x,k)=>x+.5*(a[k]+b[k]))},[0,0]));q=global(rhs,target);let en=energy(q);if(en>prev+1e-12)increases++;prev=en;}let b=metrics(baseline,target),a=metrics(q,target);cases.push({type,deg,baseline:b,arap:a,energyIncreases:increases,gate:type==="rigid"?a.anchorMax<=protocol.criteria.anchorMax&&a.edgeMax<=protocol.criteria.rigidEdgeMax&&a.freeRms<=protocol.criteria.rigidRms:null,baselineRigidGate:type==="rigid"?b.anchorMax<=protocol.criteria.anchorMax&&b.edgeMax<=protocol.criteria.rigidEdgeMax&&b.freeRms<=protocol.criteria.rigidRms:null,coordinates:{reference:p,target,baseline,arap:q}})}
const detail=[];for(const deg of [30,65,100]){let a=deg*Math.PI/180;const rest=[.02,.05],truth=rotate(rest,a);detail.push({deg,worldError:norm(sub(rest,truth)),localError:norm(sub(rotate(rest,a),truth))})}
return {protocol,vertices:N,edges:edges.length,free:free.length,cases,detail,summary:{rigidARAP:cases.filter(x=>x.gate===true).length,rigidBaseline:cases.filter(x=>x.baselineRigidGate===true).length,detailPass:detail.filter(x=>x.localError<=protocol.criteria.detailTransportMax).length}};
}
console.log(JSON.stringify(experiment(),null,2));
