# DV-PROJ-01 — semantic provenance in projection (synthetic)
2026-12-09. Complement to DV24-L1 / DV30–35, not a new numbered Da Vinci phase. Source branch: PR #4 head f933da070da483c1b706c8c60c0283ed9004cd7f. Also read PR #5 at 5cdbac2a336cedb553249ee9a8b134cf3b600c8d (divergent branch, not merged).

## Frozen experiment
Two planar candidate regions with the same mesh/material ID; known intended region at z=0. Four analytic counterexamples: opposite-facing, same-facing, coincident same-facing and outside distance envelope. 221 interior grid queries each; within each case, distances and orientations are constant (not 884 independent geometric configurations). Gate: resolve all supported queries to the supplied intended region and explicitly abstain on unsupported queries. Distance envelope 12 mm and orientation 45 degrees are fixture-specific, not production acceptance thresholds. Distance envelope is not a full ray-cast baking cage. Tie rule deliberately favors competing region for proximity-only methods; changing tie order does not supply provenance. Region ID is given by the fixture, not learned or inferred.

## Executed evidence
Python 3.13.5 / NumPy 2.3.5; OPENBLAS_NUM_THREADS=1 python experiments/dv_projection_guard.py. Exit 0; 3 aggregate assertions. 4 methods x 4 cases x 221 queries.

| Method | Correct resolutions/abstentions | Cases passed |
|---|---:|---:|
| Nearest | 0/884 | 0/4 |
| Orientation | 221/884 | 1/4 |
| Orientation + distance envelope | 442/884 | 2/4 |
| Known region + orientation + envelope | 884/884 | 4/4 |

Last policy: 663 correct region resolutions, 221 expected abstentions; zero wrong-region selections. Source local SHA-256 072d85813c5e82280cac7760e73ad05ec794e56357bed406f5f229608bc7cdc7; local Git blob 7bf3fee1e7d6456042e7b300c2066e016b78c412. Local result JSON SHA-256 245bd115c35ea374b0a8cacc0da5cc1d287a0dd9fe7e20aee8e2ef879b30f3ec.

## Confirmed scoped lesson and self-critique
Distance/orientation alone cannot identify semantic surface membership, even when two candidate regions have the same mesh/material ID. Preserve provenance during LOD construction where available; protect topology/intentional seams; report ambiguous or unsupported projections explicitly. Known-region selection is successful by construction in this fixture, not evidence that a general mapping can be recovered. An abstention is not an accepted baked texel: resolve or reject before production. Do not replace angular error with a looser gate. Next: test provenance propagation through constrained simplification on curved, folded and connected surfaces, adversarial seams and withheld configurations; compare actual ray cages and independent angular oracles. No Blender/Godot modeling or PBR integration in this public experiment; native regressions NOT_RUN. No artistic, production or Class-A certification; DV26/DV29 remain open. No private assets or measurements published, no weight update, no merge.
