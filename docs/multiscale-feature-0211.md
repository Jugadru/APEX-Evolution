# Multiscale Feature Intelligence — EVOLUTION 0.2.1.1 (BLOCKED)

Base 6910342164a7df1db406ab6e3c6f6e1f604a8330, PR #58. Workflows 48779658547, 48779658544, 48779614766 all passed 84 tests each. Prior ZIP exact SHA256 18e130737f33556ef194ea09f1be8b387004d0b36067fe0f4c8bf24803a1792a, CRC and279 manifest entries verified. Both SQLite hashes unchanged. Local 84 previous +6 new =90/90 combined, E0 exact byte reproduction. Artistic memory PR #4 at 9a5b6f44b967efe3c2ee607ddd7e0155dda74198 (799 records); PR58 cards, angular and compact-feature lessons recovered. No predecessor source modified or merge.

## Reproduce
Python 3.13.5, OPENBLAS_NUM_THREADS=1, discovery/requirements.txt; Blender 5.3 RC f78a5e153839, six archive parts SHA256 verified. Fresh output directories:
    python -m unittest -v
    node experiments/e0.js
    python -m multiscale.run prepare out/multi 3489911426
    mkdir -p out/angular_reserve
    python -m multiscale.reserve_prepare out/angular_reserve 3689546829
For out/multi/hybrid, out/multi/fresh-graph-0, out/multi/fresh-graph-1 and out/angular_reserve/angular-reserve:
    blender -b -t 2 --python-exit-code 1 --python discovery/native.py -- ABSOLUTE_SHAPE_DIR
For the three graph folders only:
    blender -b -t 2 --python-exit-code 1 --python adaptive/ray_capture_budget.py -- ABSOLUTE_SHAPE_DIR
Then:
    python -m multiscale.run evaluate out/multi
    python -m adaptive.rays out/multi
    python -m multiscale.reserve_evaluate out/angular_reserve
    python -m adaptive.rays out/angular_reserve
    python -m multiscale.archive_audit PATH_TO_PR58_ZIP
    python -m multiscale.angular PATH_TO_PR58_ZIP out/multi
Core four sources frozen before seed3489911426. Angular strip verifier frozen after initial global bound inconclusions and before seed3689546829. Supplemental archive QA and reserve scripts reproduce unchanged mesh generation. No tuning of geometry or gates after freeze; exposed cases now regressions, not external blind tests. Evidence ZIP 218 entries,217 hashes CRC PASS,17825688 bytes, SHA256 90620da3088cf63844251ec55a05231c5cf1329b447fbca36129e66a2a0b468a; source subset and new raw native buffers, prior ZIP required for historical raw-buffer audits. Startup spreadsheet-runtime warnings in some Python subprocess logs were unrelated to successful geometry execution (exit 0).

## Hybrid localized reconstruction
165 initial fit +33 leverage-selected additional +48 validation =246. Compare quadratic, central THB (82 controls), and each with single anisotropic Gaussian term, up to six starts per backbone, variable projection with rank-revealing linear solve; exclude nonconverged and rank-deficient linear models, select validation max, complexity tie-break. Dense truth used only in QA, not choice. Reconstructed two prior out-of-basis Gaussian targets from same PR58 RNG recipe but different acquisition sites; polynomial/RBF selected, dense 4.44e-16 both. Four new same-family THB+Gaussian cases select THB/RBF, worst dense 2.316e-10. Same-site pure THB 0/7 dense, hybrid 6/7 math+native, six float32 vertex buffers identical to references. Compact C2 bump out-of-family FAIL .0160137935 (validation .00536976). Historical sampled C2 variants and native topology/visual preserved. No generic multiple arbitrary feature discovery or arbitrary topology; nonlinear identifiability not proved by linear rank. No claim equal compute.

## Hidden-feature acquisition
Same 213 initial sites +33 purchases, 300 conditioned hidden compact C2 bumps, 100 per radius .015/.025/.035, amplitude .002, detection signal >=1e-4. Frozen prior coverage sites from PR58; adaptive follow-up after a hit, only final nine purchases can change, refine around best observed point at .012/.006. Duplicates count as purchases. Both detect31/300 (3/6/22 per radius); adaptive improves measured peak in27 (2/5/20) but detection count unchanged. 269 misses remain. Not a proof of localization or detection of arbitrary small features. Historical exact invisible bump preserved.

## Robust common bias
Known dictionary, three simulated channels plus/minus/known zero, same 256 sites per channel selected via leverage, 768 readings. Shared geometry and noise realization for OLS versus soft_l1; iid sigma .001 plus1% signed .02 contamination, reference mismatch group. Twelve matched: mean maximum dense error .000957335 ->.000452504; twelve mismatched .001369464 ->.000898366. Both 0/24 at .0001. No physical sensor calibration, unknown common fields still confounded; no automatic promotion. No native noise rerun.

## Continuous graph differential certificate
Known positive Gaussian graph plus .03 max(x,0)^3, actual decoded float32 rectangular lattice and original topology check. A right triangle gradient consists of two axis edge secants. At any point of its rectangle, |gx-plane_x| <= Mxx*dx/2+Mxy*dy+2e/dx, similarly y; e exact dyadic native vertex enclosure from prior certificate. Unit normal map angular path derivative norm <=1; compare squared rational gradient norm to (.01745)^2 (<(pi/180)^2). Initial global Hessian bound inconclusive on6/10 (4/7 archived,2/3 fresh). Supplemental local strip bound: use rational expneg at min squared normalized distance, second derivative bounded by min(2,max|4q²-2| exp(-min q²)), mixed by 2a min(.5,max|q|exp(-min q²))/(st). Separate axis maxima, no geometry change. All7 archived and3 fresh (including final reserve after second freeze) certified, worst .985290191 degrees. Both previous positional certificates pass on all10; archive exact original 833784 triangles vs1835008 preserved (54.56% reduction). New counts141240/131016/95200, reduction53.2756% relative to 262144 each; 3/3 native views. No old gate replaced. Continuous ideal graph absolute principal curvature <=max Hessian row sum (metric >=I), max4.249696 in synthetic inverse units; not PL curvature or a quality threshold. Shared analytic graph jets imply G2 along entire known seam; .02 max(x,0)^2 negative has continuous normal-curvature jump lower >=.01932879 >.003. Not arbitrary chart correspondence, trimmed surfaces, independent patches or Class-A.

## Near-tangent intersections
18 selected worst-depth/min-incidence native ray records from three fresh graph meshes, exact prior rational first-hit algorithm with actual Blender loop diagonals and represented rays. All18 pass,23180 candidate triangles, max exact depth .000188615146 <.001, min incidence .007531703; 8 records <.05; may repeat pixels. All original image pixels retained. Separate 12 fresh quadratic analytic configurations with +/- rational height offsets and exact discriminant; 12 two roots,12 exact tangent,12 miss, sqrt enclosures via integer arithmetic, positive roots inside stated [0,1] domain. These are analytic controls, not Blender quadratic render cases; no continuous all-rays certificate or coplanar resolution.

## Native and status
27 native meshes,81 Cycles renders,518400 BVH rays,35.5715 s summed batches (parallel, not walltime; fit/certification excluded). Prior rational C2 reexecuted, lower4.54994658176 >.003, narrow upper9.106656e-7. Historical Academy gate remains FAIL. 90 local tests and preserved historical workflows. Research remains BLOCKED: compact OOD, hidden misses, bias/noise, general surfaces/rays, historical C2. No independent art/DV26/DV29, no Class-A, no production, no Work, paid APIs or personal infrastructure. No weight updates or active memory promotion.
