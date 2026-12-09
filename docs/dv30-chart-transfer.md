# DV30-CHART — exact intrinsic compact support on developable folds

2026-12-09. Complement to DV30 and DV30-DIR; not a new numbered phase. Initial recovery c00555035d5f0c27626c09901396e79cadd8756c; subsequent DV30–35, DV30-DIR and DV28-XYZ-T01 read through 7bc2479e3f2eaefd22b3fc52eeeaa52dbdaa435f. Preserve those records. Synthetic research only, no private assets or weight changes. All examples exposed, not blind.

## Frozen protocol and reproduction
Three developable U-folds with straight legs L=0.55/0.60/0.65 m and gaps g=0.05/0.07/0.12 m, paired respectively. Radius r=g/2, arc length s in [0,2L+pi*r], y in [-0.30,0.30]. Let a=clip((s-L)/r,0,pi). Coordinates x=s on first leg, L+r*sin(a) on bend, 2L+pi*r-s on return; z=r*(1-cos(a)); normal (-sin(a),0,cos(a)). Two grids: 121/25/49 and 241/49/97 samples per straight leg/bend/transverse axis; shared endpoints omitted. Center (s0,y0)=(0.20,0) m. Intrinsic distance hypot(s-s0,y), exact on unfolded rectangle; compare XY distance, XYZ chord and intrinsic. Normalize distances by 0.23 m. Displace 0.035*w*n with w=exp(-4*d*d) for Gaussian XY or max(1-d,0)^4*(4*d+1) for compact kernels. Evaluate displacement outside exact intrinsic support, nearest sampled peak and finite-difference normals. Original DV24 numerical limits: 35 ±0.05 mm, outside <=0.001 mm, min normal dot >=0.8. This experiment is not a graph geodesic accuracy test and does not supersede separate DV30-DIR gates.

## Executed results
Python 3.13.5 / NumPy 2.3.5, 24 evaluations, all expected outcomes confirmed.

| Method | Pass/6 | Max outside displacement (mm) | Min normal dot |
|---|---:|---:|---:|
| Gaussian XY | 0 | 35.0 | 0.967590557 |
| Compact XY | 0 | 35.0 | 0.952183822 |
| Compact XYZ | 0 | 24.545134842 | 0.952183822 |
| Compact intrinsic | 6 | 0 | 0.952183822 |

Minimum sampled intrinsic peak 34.981886418 mm. The exact analytic peak is 35 mm. Native Blender 5.3 RC f78a5e153839: first gap and coarser grid, four meshes, 12985 vertices and 25344 triangles each; minimum triangle area 2.043577842414379e-5 m²; intrinsic outside displacement 0.00003173823 mm after float conversion. One 800x800 Cycles CPU render. Sectional cut needed: upper view obscures lower deformation. Native coordinate/area audit only; no global thickness, collision, geodesic solver, SubD survival, Godot, CI or independent art review. No historical suite reexecution claimed.

Local commands: python fold_experiment.py out; blender -b -t 4 --python-exit-code 1 --python native.py -- "$PWD". Local source hashes SHA256: protocol.json 602ccee3d54a7975dbd4d454b848a286b597b997d147ae05125264f6596dd21a; fold_experiment.py 7e2ad085f90f063f37dfe2fb5f15924285414bad23708f5b085483d51968f731; native.py 39d640191400aaba02afc63ef2a0029d4609eefc010757a686b9f00c66586ce3. Local results.json 7656c43d9be9ac258028ad781a4d4fa95b412cc19b2187dbd85d732568bc6ee8; native.json f15a308890103fdc7ecd1903d229efe44c10fafc7e6c9c7b9bfb018b2b902920. Local scripts, numeric output, render and mesh not hosted here.

## Confirmed scoped lesson
Use compact intrinsic support when chart and metric are trustworthy. Euclidean proximity can deform a geodesically distant layer even with a compact kernel. Known developable chart is a useful exact oracle for future graph/heat geodesic tests, not a universal arbitrary-surface solution. Inspect sections, protected-region displacement and normals, then separately check intersections and physical clearance. Retain all counterexamples. DV26 industrial reference and DV29 independent critic remain open. No production promotion.
