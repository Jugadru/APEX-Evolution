"""Label-based spatial rewrite prototype; not a general Stiny/Gips subshape recognizer.
Rules precede geometric sampling. Two distinct arrangements from the same semantic seed.
"""
from pathlib import Path
import json
R=Path(__file__).resolve().parents[1]
RULES={
 'counterpoint':[
  ('seed','expand_three_roles',lambda n:[{'role':'anchor','state':'rail'},{'role':'bridge','state':'rail'},{'role':'accent','state':'rail'}]),
  ('rail','assign_free_spatial_curve',lambda n:[{**n,'state':'curve','control':{'anchor':[[-1.4,-.4,-.65],[-.65,-.15,-.4],[.1,.28,-.47],[1.45,.5,-.48]],'bridge':[[-1.1,.34,.04],[-.45,-.25,.23],[.42,-.32,.18],[1.36,.48,.11]],'accent':[[-1.25,-.45,.73],[-.55,.42,.72],[.4,.49,.97],[1.3,-.3,.71]]}[n['role']]}]),
  ('curve','establish_width_hierarchy',lambda n:[{**n,'state':'terminal','width_gain':{'anchor':.32,'bridge':.285,'accent':.25}[n['role']], 'twist_phase':{'anchor':0.,'bridge':.6,'accent':1.2}[n['role']]}])],
 'divergent':[
  ('seed','expand_four_roles',lambda n:[{'role':r,'state':'rail'} for r in ['spine','upper_branch','lower_branch','cross_counterweight']]),
  ('rail','branch_and_cross',lambda n:[{**n,'state':'terminal','control':{'spine':[[-1.4,0,-.9],[-.55,-.12,-.35],[.2,.06,.15],[.7,.25,1.05]],'upper_branch':[[-.7,.17,-.3],[-.25,.5,.4],[.3,.62,.86],[1.28,.5,.65]],'lower_branch':[[-.55,-.4,-.48],[.05,-.58,-.4],[.65,-.4,-.07],[1.4,-.08,-.28]],'cross_counterweight':[[-.6,-.8,.58],[-.21,-.31,.52],[.18,.22,.26],[.57,.76,-.2]]}[n['role']]}])]
}
def derive(kind):
 nodes=[{'state':'seed','role':'mass-and-void'}];trace=[]
 for state,rule,apply in RULES[kind]:
  next_nodes=[]
  for n in nodes:
   if n['state']==state:
    generated=apply(n);trace.append({'rule':rule,'input':n,'outputs':generated});next_nodes.extend(generated)
   else:next_nodes.append(n)
  nodes=next_nodes
 assert all(n['state']=='terminal' for n in nodes)
 return dict(kind=kind,nodes=nodes,trace=trace)
if __name__=='__main__':
 plans={k:derive(k) for k in RULES};(R/'sketches/grammar_plans.json').write_text(json.dumps(plans,indent=2));print({k:len(v['nodes']) for k,v in plans.items()})
