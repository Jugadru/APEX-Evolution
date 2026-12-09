# DV-SEAM-COVER-T01 — semantic seam coverage and sampling fidelity

2026-12-09. Complement to DV02-WORLD-T01 and DV-PROJ-01, not a new numbered Da Vinci phase. Read PR #4 at f7ecd94200983e70c4cd21304641181f23d87684 (ARTISTIC_MEMORY.md, ARTIST_SKILL.md, DV28-XYZ-T01, DV30-CHART) and later PRs #5–11, including DV24-L1, DV30-RES, DV24-T01, DV30-U-REPL, world curvature tensors, semantic projection and DV36 Steiner paths. Separate divergent branches; no merge. Original synthetic fixture only.

## Frozen protocol
Circular arc R=0.4 m, angles [-0.9,0.9] rad; second curve offset along z by 10 mm. Uneven control sampling t=a+(b-a)*q^1.4, 25 or 101 vertices. Sample 401 points uniformly in polyline arc length per direction. Compare nearest vertex and point-to-segment distances; truncate either edge to [-0.5,0.5] rad for negative controls. A decoy curve has z offset 2 mm. The intended region and expected endpoint landmarks are provided, not inferred. Gates for this synthetic fixture: each direction sampled separation 9.8–10.2 mm, tangential endpoint coverage error <=0.2 mm, reject wrong region. These do not replace vehicle seam or safety gates. Protocol frozen before run; SHA256 596707ac6cf9fc0de1adb7332d21e678e2e7bb14cdcd6f3cdf9dfbf9eb3bb8b7.

## Real execution
Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0. OPENBLAS_NUM_THREADS=1 python experiments/dv_seam_coverage.py > results.json. Two runs returned identical JSON bytes. Five assertion groups executed; includes expected failures and a cyclic rigid-axis rotation/translation check of segment distances (not of endpoint chart test).

| Case | Max A→B (mm) | Max B→A (mm) | Worst nearest vertex (mm) | Expected and observed |
|---|---:|---:|---:|---|
| Full, coarse B | 10.014419 | 10.014418 | 22.400427 | PASS |
| Full, coarse A | 10.014418 | 10.014419 | 22.400427 | PASS |
| Truncated B | 159.249747 | 10.001227 | 159.249747 | FAIL |
| Truncated A | 10.001227 | 159.249747 | 159.249747 | FAIL |

Both truncated cases omit 160 mm of intended arc length at each endpoint of the truncated edge. One directed measure alone accepts the covered portion. Nearest-region selection chooses the decoy; the declared semantic edge passes while decoy fails. Nearest-vertex estimates exaggerate the full seam max by 12.400427 mm relative to the analytic 10 mm offset; point-to-segment max error 0.014419 mm on this fixture. Local source SHA256 2793b4204d266063a3e878674aee653fe0f69caa5224f8e1662180ff5ae9627e; uploaded blob 46c8285f3d80464aca0ae65a0ee537eb784e2865; results SHA256 e63fcab77da820faec565ec9e40d522e7804135ca6ab24b262537bd72f13d775.

## Skill card / transfer rule
CONFIRMED, scoped to sampled polylines with declared semantic boundary and analytic circular fixture: distinguish vertex discretization error from a real seam gap, measure both directions and declared endpoint coverage, do not choose a neighboring surface merely by proximity. This complements, not replaces, DV-PROJ-01. For a vehicle beltline, recover the actual exterior boundary and landmarks from each exported panel; report uncertain correspondence explicitly; use matched world normals and curvature only for interfaces intended to be smooth. Check the full seam, not just the visually convenient subsection. Intentional clearance must not be confused with G0 continuity.

Self-critique: same analytic shape translated in z, not arbitrary surface seam; nearest segment is a sampled geometric distance, not a semantic matching algorithm or global thickness guarantee. Endpoint test uses known chart and is not rotation invariant by itself. Decoy labels and 10 mm gap known by construction; no learned provenance. No native modeling, global intersections, curvature continuity or independent artistic evaluation in this exercise. DV26 industrial and DV29 independent critic remain open. No private geometry, production files, images or measurements published. No weight changes or automatic promotion.

Before the next actual modeling task: read the latest central artistic memory and separate research PRs, destination AGENTS and acceptance criteria; preserve old candidates; classify seams, reconstruct with shared semantic curves and independently verify regularity, thickness, contact, clearance, silhouette and reflection. Maintain failed controls and record only reproducible scoped lessons.

## Concurrent updates recovered before handoff
PR #4 advanced to 3b7426e368c0336f75111d28577ee2085906a258. Read the appended memory/skill guidance and DV30-HEAT-T01: heat FEM passed 12/12 controlled cases, Dijkstra 2/12, Euclidean 0/12; this is distinct from the Steiner-path DV36 candidate in PR #11. Also read PR #12 CRITIC-DETAIL-T01 at cefd9acb3908a676694d90f3d364e8f7ad4b75a8. Its one-to-one landmark matching passed 32/32 point classifications, while bidirectional nearest coverage passed 24/32. Therefore seam coverage alone must not be equated with unique landmark correspondence: use one-to-one matching or explicit monotone curve registration where appropriate, then assess normals and curvature on intended joins. These results are reported by their respective sources, not rerun here. No changes to those branches.
