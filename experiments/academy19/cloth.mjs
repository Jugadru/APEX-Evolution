function clothExperiment(){
const cfg={n:3,dt:1/120,steps:150,iterations:16,gravity:-9.81,thickness:.04,stretchCompliance:1e-9,bendCompliance:1e-5,criteria:{maxStrain:.03,minGap:.0399,maxAngleError:.12},note:"Two disconnected layers of one fixture; lower triangle fixed. Discrete vertex-face constraint on an oversized face, no edge-edge or CCD; not general cloth self-collision."};
const add=(a,b)=>a.map((x,k)=>x+b[k]),sub=(a,b)=>a.map((x,k)=>x-b[k]),mul=(a,s)=>a.map(x=>x*s),dot=(a,b)=>a.reduce((s,x,k)=>s+x*b[k],0),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],norm=a=>Math.hypot(...a),unit=a=>mul(a,1/norm(a)),wrap=a=>Math.atan2(Math.sin(a),Math.cos(a));
let n=cfg.n, rest=Array.from({length:n*n},(_,i)=>[(i%n-1)*.18,(Math.floor(i/n)-1)*.18,.42+(i%n-1)*.03]);const faces=[];for(let y=0;y<n-1;y++)for(let x=0;x<n-1;x++){let i=y*n+x;faces.push([i,i+1,i+n],[i+1,i+n+1,i+n]);}
const edges=[],edgeMap=new Map();for(const f of faces)for(let k=0;k<3;k++){let a=f[k],b=f[(k+1)%3],c=f[(k+2)%3],key=[Math.min(a,b),Math.max(a,b)].join(",");if(!edgeMap.has(key)){let e={a,b,c,d:null,len:norm(sub(rest[a],rest[b]))};edges.push(e);edgeMap.set(key,e);}else edgeMap.get(key).d=c;}
const hinges=edges.filter(e=>e.d!==null);
function angle(p,e){let a=p[e.a],b=p[e.b],c=p[e.c],d=p[e.d],u=unit(sub(b,a)),v=unit(cross(sub(b,a),sub(c,a))),w=unit(cross(sub(d,a),sub(b,a)));return Math.atan2(dot(u,cross(v,w)),dot(v,w));}
const theta0=hinges.map(e=>angle(rest,e)), floor=[[-2,-2,0],[2,-2,0],[0,3,0]];
function inside(p){let [a,b,c]=floor;return [[a,b],[b,c],[c,a]].every(([u,v])=>cross(sub(v,u),sub(p,u))[2]>=0)}
function run(mode){
let p=rest.map(v=>v.slice()),vel=p.map((v,i)=>[0,0,-.15*(i%n)]),maxStrain=0,maxAngle=0,minGap=Infinity,trace=[],contacts=0,allInside=true;
for(let step=0;step<cfg.steps;step++){let old=p.map(v=>v.slice());p=p.map((v,i)=>add(v,mul(add(vel[i],[0,0,cfg.gravity*cfg.dt]),cfg.dt)));let le=edges.map(()=>0),lb=hinges.map(()=>0),lc=p.map(()=>0);
for(let it=0;it<cfg.iterations;it++){
for(let k=0;k<edges.length;k++){let e=edges[k],d=sub(p[e.a],p[e.b]),l=norm(d),g=mul(d,1/l),alpha=cfg.stretchCompliance/cfg.dt**2,dl=(-(l-e.len)-alpha*le[k])/(2+alpha);le[k]+=dl;p[e.a]=add(p[e.a],mul(g,dl));p[e.b]=sub(p[e.b],mul(g,dl));}
if(mode!=="distance+face")for(let k=0;k<hinges.length;k++){let e=hinges[k],ids=[e.a,e.b,e.c,e.d],C=wrap(angle(p,e)-theta0[k]),eps=1e-6,gs=ids.map(i=>[0,1,2].map(j=>{p[i][j]+=eps;let plus=angle(p,e);p[i][j]-=2*eps;let minus=angle(p,e);p[i][j]+=eps;return wrap(plus-minus)/(2*eps)})),alpha=cfg.bendCompliance/cfg.dt**2,den=gs.reduce((s,g)=>s+dot(g,g),alpha),dl=(-C-alpha*lb[k])/den;lb[k]+=dl;ids.forEach((i,j)=>p[i]=add(p[i],mul(gs[j],dl)));}
if(mode!=="distance+bend")for(let i=0;i<p.length;i++){if(!inside(p[i])){allInside=false;continue}let C=p[i][2]-cfg.thickness,dl=Math.max(0,lc[i]-C)-lc[i];lc[i]+=dl;p[i][2]+=dl;if(dl>0)contacts++;}
}
vel=p.map((v,i)=>mul(sub(v,old[i]),.995/cfg.dt));const strain=Math.max(...edges.map(e=>Math.abs(norm(sub(p[e.a],p[e.b]))/e.len-1))),ang=Math.max(...hinges.map((e,k)=>Math.abs(wrap(angle(p,e)-theta0[k])))),gap=Math.min(...p.map(v=>v[2]));maxStrain=Math.max(maxStrain,strain);maxAngle=Math.max(maxAngle,ang);minGap=Math.min(minGap,gap);trace.push({step,strain,angle:ang,gap});
}
return {mode,maxStrain,maxAngle,minGap,contacts,allInside,gate:maxStrain<=cfg.criteria.maxStrain&&maxAngle<=cfg.criteria.maxAngleError&&minGap>=cfg.criteria.minGap&&allInside,trace,final:p};
}
return {cfg,rest,faces,floor,edges:edges.length,hinges:hinges.length,cases:["distance+bend","distance+face","distance+bend+face"].map(run)}
}
console.log(JSON.stringify(clothExperiment(),null,2));
