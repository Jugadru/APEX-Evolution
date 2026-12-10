# ASL 0.6.1-C REV2-C1 — Reflection Intelligence (2026-12-10)

Memory recovered before research at af1e995c5f629239c3020f26e2b6ea41657c4b8f (565 records). Registry base 26988ff23228d2b103ca5643366d0cd838838036. REV2-B archive SHA256 77dd7e84929dc5d7c4b6c1f52f01609147d41d3b6e7206614c3ee6a2a014ca98, 81 manifest entries and six Blender parts verified. 152 prior Python methods rerun (includes report checks), 12 new verification methods. Original analytic shape, projected trim and protected mechanical parts retained. No production, weight change or merge.

## ASL-061CR2C-NORMAL-FAIL — Analytic corner normals alone do not guarantee interior shading fidelity
Status: NEGATIVE_CONTROL.
Evidence: Same REV2-B geometry; 4 shading candidates per lens/panel: flat, global smoothing, split layers, analytic corner normals. All fail new <=1 degree normal/<=2 degree reflection max gates. Analytic top RMS .533686/.451437 vs flat 2.404710/2.597335 degrees, but maxima 4.716993/5.784500; global smoothing mixes skin and wall normals, wall error 76.147/113.567 degrees.
Limits: Two known graph fixtures, normalized barycentric interpolation and fixed view directions, not physical radiometry or aesthetic judgment.
Reuse: Protect sharp semantic boundaries. Compare flat, smoothing and analytic reference on identical geometry; evaluate max and RMS interior error, not only vertex normals.

## ASL-061CR2C-SPLIT-FAIL — Shading-driven midpoint refinement can destroy geometric normal fidelity
Status: NEGATIVE_CONTROL.
Evidence: Conforming midpoint refinement passed interpolated-normal gates, but original geometric face normal gate failed: panel 101.642912 degrees, lens 8.489475 degrees on expanded 259-point barycentric test. Both retained. Correct shading concealed narrow geometric faces.
Limits: Specific green/red refinement and sampled graph geometry; not proof all midpoint algorithms fail.
Reuse: Never substitute custom-normal accuracy for geometric face-normal and chord limits. Recheck dense probes, UV triangle shape, topology and exact contact after refinement.

## ASL-061CR2C-DUAL-REFINE — Dual geometric and shading-aware semantic retriangulation
Status: SCOPED.
Evidence: Same analytic reference and discrete footprint, 8 CAD parts (24 files) identical. Geometry-driven Delaunay plus shading refinement: lens 16748, panel 19076, assembly 44670 triangles (vs REV2-B 26514 and REV2 96506). Dense 4404554 probes: .181452/.174340mm and 6.999996/7.199888deg geometric; extra 2227786 shading probes .761193/.706865deg. Seat uncovered 3.6904e-8mm², gap 1.995465mm. 270212 exact stored triangle candidates zero improper contacts. 152 prior +12 new verification methods; 20 native default OBJ imports zero degenerates.
Limits: Higher density than REV2-B, sampled not continuous, global per-region retriangulation, no fresh full deterministic replay, no exact decoded/global assembly certificate or independent art approval.
Reuse: Refine geometric chord, face normals and interpolated shading simultaneously; keep separate targets, semantic edges, coverage and independent reserve, retain efficiency tradeoff.

## ASL-061CR2C-NATIVE — Native corner transport and position-based triangle bijection
Status: SCOPED.
Evidence: Default Godot OBJ decoded face/corner bijection 2/2 via bipartite geometric assignment after nearest-centroid ambiguity; max position .006562/.007664mm, normal .021007/.132973deg. Blender OBJ wall corner error .757068/.758469deg fails .5deg gate despite skin <=.037deg. Direct Blender authoring with sharp wall edges, flat walls, custom skin normals, save/reopen yields .036591/.034542deg. Native interpolated skin passes <=1deg and reflection <=2deg, Godot max .747201/1.415748deg.
Limits: Separate Blender authoring route is not a repair of Blender OBJ importer. Finite position-based matching, no exact native geometry certificate or production export qualification.
Reuse: Read actual decoded corners, enforce one-to-one assignment, preserve failed importer, explicitly protect hard interfaces. Reopen authored file and measure again.

## ASL-061CR2C-FAIRING-FAIL — Constrained fairing cannot be inferred from smoother shading
Status: NEGATIVE_CONTROL.
Evidence: 12 shared exterior transition width/blend candidates, two lattices for each graph: 0/12 jointly pass >=10% fixed/updated bending reduction, <=.5mm drift and <=2deg normal drift. Best common admissible minimum reduction 2.895969% (45mm/.1), drift .300761mm, normal drift 1.602685deg. No redesign applied. Native diagnostic stripes smoother with analytic normals but concentrated bands remain.
Limits: Restricted width/blend family, finite-difference Hessian and quadrature; not universal infeasibility. Further boundary constraints not evaluated because numeric gate already fails. No optical anatomy, feature-aligned general topology, generic DSL, DV26/DV29 or complete REV2-C/0.7.
Reuse: Separate reflection interpolation, shape fairing and aesthetic quality. Preserve both physical metric energies, displacement and angular limits; no automatic promotion of visually smoother diagnostic.

## Local evidence
Archive APEX_Shape_Language_0.6.1-C_REV2-C1_Reflection_Intelligence.zip, 64191187 bytes, 169 files, 168 manifest entries and CRC verified. SHA256 d6c263502907af364ca2aaa9fef3d4649bd03d648972ba307b319613d2ea9305.
- normals.py d85ebef5c6f805c77452493d70d16a590c72f435d0b3ea22b75b42973e487eff
- recover.py 347af3a3d2c4a8073b508015a1484fabb45893b1ac82ebec73a7ee21cf1ff1b9
- recover_lens.py c00eab55c3b93110e64367c2f3fd57d9a070d05813acbfb33782aad9ad2e5eaa
- fairing.py 4c245433482995563e26ecd0924c06cb837e4ee92304acc1afa3c1a71c7cc065
- evidence/normal_study.json 9ac769aceb36483f113ee948564f3b0bebdb46f38995372825f1bec0e3201a99
- evidence/final_audit.json 581d859bc73ac88806fc577b4119cff06347820ebf2dcb257074017e43c78059
- evidence/native_reference.json e49017742c02a14cc4e4aa8d3a8a686259adf5fef2bc0cc2181f83e723564c93
- evidence/verify.log 37e14b80f9f50c3faedbd4d53730c8e2d87e1e3d826caf9c67d8c8ddbae11cc5

Reproduce using local README and CRITERIA: restore exact nested baseline; normal study, fairing, failed split, recovery per part, select, dense/exact audit, native default import, match, explicit Blender author/reopen, native reference, render, verify. Blender 5.3 RC f78a5e153839 and Godot 4.7.2 ed1daf0bf. Actual Workbench and Cycles diagnostic views, no optical radiometry. Do not promote the failed Blender OBJ transport, failed fairing or visual prototype. No local source/model binaries published. Independent art and full 0.6.1/0.7 remain blocked.

Concurrent registry update reconciled against 976fb444e529d4dfbf5b7df9d1308aa258fa8465; no prior record replaced.
