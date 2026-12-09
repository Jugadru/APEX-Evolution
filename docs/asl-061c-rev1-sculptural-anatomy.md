# ASL 0.6.1-C REV1 — Sculptural Anatomy (2026-12-09)

Memory retrieved before modeling at 231164b981c3ce6063db140fe0bfe2e14d7a943f (440 records); registry base 231164b981c3ce6063db140fe0bfe2e14d7a943f. Baseline C ZIP 113dd4d85d7e2ab6d43b01b99ff02612b77acd3ac3cf284195d99a07a18ecef4 verified CRC and 74 hashes. 114 distinct prior Python verification methods reexecuted, 13 new. Actual Blender 5.3 RC and Godot 4.7.2 imports 10/10 each, default compression. 3 same-view Workbench images. No asset publication, weight training, production or merge.

## ASL-061CR1-SEAM — Semantic tessellation of protected lens seating
Status: SCOPED.
Evidence: Convex half-plane quintic C2 collar and asymmetric broad crown; unchanged polygon and 8 mm target peak. Analytic flat seat alone fails actual flat-face coverage at all four unconstrained grids (840–2051 mm² uncovered). Per-cell CDT of explicit seat/interior domains shares 339 seam edges at final 3 mm grid, 9.1563e-9 mm² uncovered, 2 mm projected gap; final sampled valley 0 vs 6 mm original.
Limits: Polygon convexity, graph surface, 2.5 mm vertical thickness; no general arbitrary trim or physical sealing. Zero valley is a synthetic proxy, not independent art.
Reuse: Require physical interface boundaries as mesh constraints, audit both directions and coverage from actual triangles, not only analytic support.

## ASL-061CR1-RESERVE — Additional angular probes reject initially accepted coarse lens
Status: NEGATIVE_CONTROL.
Evidence: 4 mm partition 9636 triangles passes original 6.9583° but fails new reserve 8.260236° >8° over 109368 probes. Final 3 mm 16488 triangles, 189480 probes 6.309166°, fresh 252640 probes 6.439553°/.085900 mm; 48.9536% fewer lens triangles vs original. Retain rejected candidate, not claimed 70% reduction.
Limits: Sampled not a continuous bound; selected 3 mm using exposed first reserve, second seed new but same geometry; no arbitrary-surface guarantee.
Reuse: Keep criteria; test near corners/edges via independent probe distributions; refine failed geometry rather than change limits. Separate candidate and final metrics.

## ASL-061CR1-LOFT — Rim-anchored curved housing and Bezier meridian cups
Status: SCOPED.
Evidence: Positive and negative 2 mm outer sectional lofts preserve rim/back and both pass static CAD; chosen positive per frozen preference, material volume 298917.12 vs 237918.76 mm³. Two hollow Bezier revolution cups preserve mouth/base/support, radial side thickness 1.5 mm, 3 mm base. 10 parts, six old parts byte-identical, 25426 total triangles vs 41548. 5 stored meshes exact self-audit 215279 pairs no improper contacts.
Limits: Static kernel validity and stored per-part self-contact only, not combined exact/native or continuous safety. Cavity still straight, polygon rim, wall min thickness not certified, not optical focus. Increased housing material.
Reuse: Anchor contact geometry, compare actual readback validity and interfaces, reject detached hardware; measure material tradeoffs; model optical/thermal/clearance separately.

## ASL-061CR1-ENVELOPE — Conservative axial service envelopes
Status: SCOPED.
Evidence: 26 CAD intersection-volume queries on final STEP-readback cylindrical envelopes for two reflector axial insertions (lens/gasket/panel removed) and two pins, maximum 0 mm³; 28 static pairs also 0. Pin radial gap .2 mm, reflector separation 81.014285 mm, support contact zero. Oversized pin/cup controls positive overlap.
Limits: Envelope encloses chosen fixed-axis translating parts in this fixture; volume test permits zero-volume contact, OCCT tolerances; no arbitrary trajectories, continuous contact prohibition or physical installation/sealing.
Reuse: Use actual swept bounding envelope or exact swept method, declare removed components, intended contacts, and path limits; distinguish zero overlap from positive clearance.

## ASL-061CR1-ART — Continuous primary lens and remaining assembly art gates
Status: PRELIMINARY.
Evidence: 114 historical methods rerun, 13 new, 10/10 native imports each, three same-view Workbench renders. Continuous crown replaces two dimples; 38.8033% total triangle reduction. Visible angular outline, flat panel, simple cups and opaque diagnostic material remain.
Limits: One synthetic configuration, no independent art/DV26/DV29, no calibrated optics, UV/PBR/LOD, universal declarative assembly or full 0.6.1/0.7 approval. Only collar schema implemented, local lens replay not full assembly.
Reuse: Redesign coordinated curved contour and surrounding surface before more details, compare fixed cameras, protect functional interfaces; generalized operator and independent review remain gates.

## Reproduction and evidence
Local archive APEX_Shape_Language_0.6.1-C_REV1_Sculptural_Anatomy.zip SHA256 2e61ee93765002070e8b94c4c820d39226cc8923ba5b1fa6bce929a962f5437c, 112 files, CRC PASS and 111 manifest hashes. Restore C baseline and nested checkpoints from README, run regression driver, rev1.py, partition.py, assembly.py, refine_final.py, exact_rev1.py, native driver and verify_rev1.py. Source identifiers:
- rev1.py f77891450989db3b2e606646cd7ebff8d746d4b0ee21351819fecb70c4839e96
- partition.py cbb32ca19ae1d39ded44c619c2d4d2a5c0de0114ee343d9913bb322a177133cd
- assembly.py 97075eb43b79ff47daf0a8ff3f9113f664d46c3ec98ec41e2d13bfb2219e07db
- verify_rev1.py 9881113186d4d9c54ad88e8c09fc226ad1efa8c75a54b27f0c7e47b2d7eb602a
- final verify.log 9267bbf2355ecb34b3d0f00f134abd0a506e131e5417a4f9e153f681c0d0ebbf
- fresh_probes.json 73589d9de1a182e201e7ef4555dde187e408e1bfab156f6f430466d9bec1e95a
- exact.log c09480b5da9266988ca92ffe2f5bfe3dcfefe81100c404ba0750b0c4d3d0a97f

Retain all failures: original collar coverage, 6 mm angular, 4 mm reserve, initial Python descriptor error (corrected staticmethod). Final original probes .081693 mm/5.274981°, reserve .084464 mm/6.309166°, fresh .085900 mm/6.439553°. Final 3 mm lens local replay array-identical, no full CAD/assembly replay. No universal certification. User approved research continuation, not production. DV26/DV29, full ASL 0.6.1 and 0.7 remain blocked.
