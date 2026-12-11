# Adaptive Certified Geometry — EVOLUTION 0.2.1.1 (BLOCKED)

Base d0cac0a0118f44d6257d933e6fa3fb1ce38a8c2c, PR #48, 48600469979 / 48600469905 / 48600412362 all PASS, 76 tests each and E0. Previous PR48 raw evidence ZIP unavailable locally; reconstructed five necessary source blobs exactly from GitHub (continuous/study.py, tess.py, ray_exact.py and two test files), extracted prior PR42 archive (219/219 manifest), two SQLite hashes unchanged. Local 76/76 prior + 8 new = 84/84, E0 byte identical. Artistic memory PR #4 at 98176008babf32dd4ccf3f90cc45dd0f37b5f719, 731 records. No prior source files changed or merge.

## Reproduction
Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, Pillow 12.3.0, OPENBLAS_NUM_THREADS=1. Blender 5.3 RC f78a5e153839, six archive parts SHA256 checked. Fresh folders:
    python -m unittest -v
    node experiments/e0.js
    python -m adaptive.run prepare result_new 2916860838
    python -m adaptive.budget result_new reduced_new
For each shape directory in reduced_new run:
    blender -b -t 2 --python-exit-code 1 --python discovery/native.py -- ABSOLUTE_SHAPE_DIR
    blender -b -t 2 --python-exit-code 1 --python adaptive/ray_capture_budget.py -- ABSOLUTE_SHAPE_DIR
Then:
    python -m adaptive.run evaluate reduced_new
    python -m adaptive.rays reduced_new
    python -m adaptive.revision prepare revision_new reduced_new 434687947
Repeat both Blender commands for every shape in revision_new, then:
    python -m adaptive.revision evaluate revision_new
    python -m adaptive.rays revision_new
    python -m adaptive.dual_audit revision_new reduced_new
    python -m adaptive.coverage 3364292213
Core freeze before seed 2916860838, revision freeze before seed 434687947, coverage freeze before seed 3364292213. Budget helper, bounded capture and exact prior dual audit are post-freeze execution/QA additions, no gate tuning. Freeze manifests and seeds in evidence ZIP. New cases from known distributions, not externally blind; exposed cases become regressions.

## Local and dual bounds
Known positive Gaussian graph + cubic truncated term. Rational exp upper bounds per axis strip. For t>=0, |4t-2| exp(-t)<=2; |q|exp(-q²)<=1/2 (exp(q²)>=1+q²). Bound local pure second derivative using min of global 2 and local product, cross using other axis <=1/2, cubic bound .18 max(x,0). Young inequality bounds mixed term by separate strip budgets; Taylor barycentric variance yields (Mxx+Mxy)dx²/8 + (Myy+Mxy)dy²/8. Add native rational z discrepancy from unchanged continuous.tess.certify_vertices on actual float32 x/y; lattice ordering, faces and triangle counts verified. First dyadic adaptive 1e-5 per axis: 5/5 local certificate and all native views pass, 47.365% triangle reduction, max local 1.9959861e-5 but historical global bound fails 0/5 (max .001048444). Finer 2e-6 variant 551670–763904 triangles exceeds 262144, rejected by reduction objective after freeze, native NOT_RUN; retain input data and metadata. No automatic replacement of historical global bound.
Revision uses physical aspect ratio and width caps from previous global Hessian formula (proposal target .000085 with .99 margin) plus local strip constraint, greedy largest acceptable float32 interval, exact final checks. 3 historical +2 exposed first batch +2 fresh reserve, all 7/7 both local and prior exact global certificates and original native gates, 833784 vs 1835008 triangles total (54.562% reduction). 88556–144956 triangles. Local max 1.8369181e-5, unchanged global exact max 8.3341095e-5, depth .0004501343 <=.001, normals .382733 deg <=1, mask/ray IoU 1. Both new reserve paired with original 513x257 baseline. Five reference buffers identical between new operations; PR48 original ZIP unavailable so cannot claim byte identity against that archive. Global certificate independently replayed exactly on all 7. Not arbitrary trimmed surface, continuous normals, mesh C2, injectivity outside projected rectangle, global ray or production certificate.

## Ray audit
Use actual native loop triangulation and represented camera arithmetic, prior exact slab/triangle oracle on nonuniform monotone lattice. Worst depth and minimum incidence common ray per case/view, 30 first-batch +42 revision selected records (can repeat same pixel; not 72 independent unique rays). All 72 pass exact squared distance <=.001², 94136 triangle candidates, max exact .000450263738, min incidence .006495535, 34 records <.05. Coplanar control yields ambiguity, not absence. All original native ray pixels retained; no excluded rays or continuous analytic first-hit proof.

## Region selection
165 fit +33 acquisition +48 validation, 246 readings. Baseline prior redistributed single-region leverage, joint mean normalized leverage over nine region hypotheses with Sherman-Morrison update, then full-rank validation-based selection. Candidate pool values not used in choosing sites; simulation generates truth. Same historical seed 128910779 6/8 ->8/8; fresh seed 2916860838 7/8->8/8, max dense 4.963e-13. Two fresh out-of-basis Gaussian controls 0/2, .0125358/.00525694 errors. Same-basis generator, discrete region bank, reuse validation for selection, no native THB rerun or universal region discovery.

## Hidden details
213 initial points +33 additional, 300 synthetic hidden compact C2 bumps per study, centers conditioned on no initial intersection, radii .015/.025/.035, peak .002. First maximin 9/300 vs uniform random 15/300. Revision finite center/radius bank weighted equally by radius, greedy coverage at signal >1e-4, new 300 cases: coverage 20/300, maximin 18/300, random 11/300. Small conditional synthetic tests, different seeds, no claim of universal superiority. Exact rational radius .005 bump at [.25,.58] outside all 246 observations, peak .002 >2*gate. All other missed features remain; no finite transcript uniqueness.

## Common bias
Known Gaussian dictionary and simulated three-channel acquisition (+,-,known zero reference), iid sigma .001, reversing and common field, reference mismatch group. Same 768 readings each; 256/256/256 random vs greedy information design with repeated sites, vs 192/192/384 reference-heavy. Twelve matched +12 mismatched, all policies 0/24 at 1e-4. Mean maximum error matched .000682587/.000432719/.000477945, mismatched .001338227/.001051538/.001175241. Design and noise realization differ across policies; paired geometry parameters, no physical calibration. No promotion; preserve prior differential and ambiguity failures.

## Native execution and preservation
15+16 actual Blender meshes, 45+48 Cycles 80x80 renders, 595200 BVH queries, 76.041845 s summed native batches excluding fit, certificate, capture. Historic oracle rerun: sine lower 4.54994658>.003, narrow bound 9.106656e-7, all old gates and failures intact. 84 local tests, no Godot requested, no Work, paid APIs or personal infrastructure. No independent art/DV26/DV29, Class-A, physical or production approval. New cards scoped, no active promotion or weight changes.
Evidence ZIP 280 entries, 279 hashes, CRC PASS, 169267272 bytes, SHA256 18e130737f33556ef194ea09f1be8b387004d0b36067fe0f4c8bf24803a1792a. Local raw evidence only; public repo no assets. Archive is reproduction subset with all 84 test sources, not full Git checkout or recovery of missing PR48 ZIP.
References: https://doi.org/10.1137/140995246 ; https://www.nist.gov/publications/self-calibration-reversal-redundancy-error-separation-and-absolute-testing .
