# Leonardo DV43–45 — scoped operator integration
2026-12-09. Research only. Recovered 417 artist records at a767ad39dd354be1e6c08315e98c7b4752c17502. No production promotion, full car, asset publication, weight change or merge. DV26 industrial reference, DV29 independent artistic review and general DV38 remain open.

## DV43–44
Rule-based routing with explicit caller-supplied intent and prerequisites; no inferred anatomy or learned policy. Five executable operators: XYZ tensor spline, harmonic quad chart, constrained planar-domain trim, developable chart brush and sparse local repair. Five supported tasks routed correctly and executed via dispatch; four unsupported tasks refused before editing (broad defect without intent, closed without chart, unregistered reference, production collision requirement). This tests the declared contract, not autonomous semantic interpretation or universal selection. Input metadata is trusted, not comprehensively verified; caller must establish topology and scope. No collision proof. Seven prior DV40–42 helper definitions recovered without top-level experiment execution.
[operators.py](https://github.com/Jugadru/APEX-Evolution/blob/40d75dce2235ffaae95725e2be3874e5c63b0136/experiments/leonardo_dv43_45/operators.py) and [prior_operators.py](https://github.com/Jugadru/APEX-Evolution/blob/40d75dce2235ffaae95725e2be3874e5c63b0136/experiments/leonardo_dv43_45/prior_operators.py) are exact copies of local tested files, Git blobs 8993940cd9982bfeb3cd5162840f924ebfd83726 and 090fad9ff1649d52cb0f6bb38902956fb5f46cb0.

## DV45 controlled numerical demonstrations
Frozen protocols, seeds 4345 and 94345. New original synthetic geometries, not independent industrial or artistic evaluation. 500 reserved analytic samples per fit/retopology/composition; one-way closest-triangle errors, normal P95. Fixed RMS <=2 mm, max <=8 mm, normal P95 <=8 deg; positive triangle area >1e-12 m². Trim loops 2 and domain area error <=1e-10; brush 18 ±.05 mm peak, outside <=.001 mm, field max <=1 mm, min normal dot .8; repair precision >=.95, recall >=.90, RMS reduction >=.85, max <=2 mm, outside change <=1e-6 mm.
| Case | Result |
|---|---|
| Folded lip | 121 XYZ samples, degree-five spline, 6144 triangles, RMS .07864266 mm, max .15469636 mm, normal P95 1.77615 deg. |
| Twisted disk | 3456 shuffled input triangles, supplied four corners, 768 output quads / 1536 triangles, RMS .27247641 mm, max .71499407 mm, normal P95 4.30448 deg. Min UV determinant .000481105. |
| Concave aperture | 832 triangles, two loops checked, Euler 0, domain area error 5.5511e-17 m². No walls/thickness. |
| Folded return | Known exact developable chart, 18 mm peak, zero outside motion; ambient brush control leaks 10.887086 mm; min normal dot .977936; independent expanded polynomial field error 7.553e-14 mm. |
| Sparse panel | 12 signed 8 mm corruptions; protected known crease; 12 TP/0 FP/0 FN, RMS .69829725 to .000079479 mm, max .00137586 mm; zero outside change or post flags. |
| Folded trim composition | Constrained trim followed by XYZ spline, separate folded shape, 13312 triangles, two loops, chart area discrepancy 1.11e-16 (dimensionless), RMS .13136975 mm, max .42191005 mm, normal P95 5.20484 deg, corner error 1.78e-13 mm. |
All six scoped tests passed. Height-only polynomial control has vertical RMS 144.64955 mm, a distinct metric from closest-triangle distance; no fair universal backend ranking. Retain broad-defect and unprotected crease counterexamples; no ability to infer correct feature intent. Composition is a generic open skin, aperture corners sharp, not a professional vehicle component. No symmetric Hausdorff, global intersections, clearance, thickness, Class-A, UV2, LOD, PBR or GPU benchmark.

## Actual execution and archive
95/95 historical artifact tests rerun from 11 CRC-checked archives, not full regeneration. 10/10 new tests, 9/9 GLBs imported in Blender 5.3 RC and Godot 4.7.2, 47904 triangles, zero area degenerates, 768 native editable quads. Two Workbench final renders; initial cropped images preserved, camera scale corrected. Godot triangle counts only. Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, Trimesh 4.11.1, Shapely 2.1.2. E0/full Evolution source branch suite NOT_RUN. No external implementation copied.
Local APEX_Leonardo_43_45.zip: 43 entries, 4590904 bytes, SHA256 b9fcd4941ed8cc2c2e924ca541d1e83c604c83aeed966f39817bee18442ecf26; CRC and per-file manifest checked. Archive not hosted publicly. Commands: sha256sum -c protocol.sha256 composition_protocol.sha256; OPENBLAS_NUM_THREADS=1 python experiment.py; python composition.py; blender -b -t 4 --python-exit-code 1 --python native.py; godot --headless --path . --script verify_godot.gd; python -m unittest -v test_leonardo; python regressions.py (requires historical archives).
| File | SHA256 |
|---|---|
| operators.py | 4ae033e1df6f806cab44e42c31f07db97b5738c691e618b685f7389126e1c48f |
| prior_operators.py | 81986bb10cbf59a00e803ed6551d4ec35175da1346538b5b73d6e2a04f29ec21 |
| experiment.py | a66b6d432c16155772d296e6ba40a6f8e0342bafecaeeed929a597ac14ba6d61 |
| composition.py | 664cea024f64cd3eacc197ee285db2bd85efb0b5b5f22034dbb6b6815be66c39 |
| protocol.json | 26c3928add255d7dc0ca905b20fa84adb29840ade83e4810ca16ff7c65fa87fc |
| composition_protocol.json | 882ae45a839a65e115c3663db616894b987be2b8a24041d76873de81edc31c6e |
| results.json | e7470a64cbd27e875c3ad656e854c5696d424e818879a88ab14d728a591750fc |
| composition_results.json | d712edd61810c78e964db570c3972b5de5a3b67fa74d92896da64c33ecde67c6 |
| tests.log | d40d2038d47197a8b0d2f3ff4522f8e8e384cc18261d02f2ba311ca550532e97 |
| regressions.json | 10f5d83ab00594c4899e5ac50ab159237933e014411dd612f52fe8a1b3c1750b |
| blender_import.json | 824a24c0944ec2878219164ab2d046ff04434104c9a83efef7804fa600cfe226 |
| godot_import.json | 04f05d10f61d97881fc22b3e89589a156fb5e947bb210ab41fe78c63086b7a7e |

## Disposition
DV43–44 scoped prototype PASS. DV45 controlled integration PASS; professional artistic competency NOT_RUN. All exposed cases are regressions, not future blind holdouts. Next research: geometry-derived topology/feature descriptors with abstention, broad/semantic defect analysis, feature-aligned charts, verified geometric constraints and independent art evaluation on authorized references. Do not lower existing gates or call this full Leonardo artistic homologation.
Sources: https://doc.cgal.org/4.10/Surface_mesh_parameterization/index.html ; https://shapely.readthedocs.io/en/latest/reference/shapely.constrained_delaunay_triangles.html .
