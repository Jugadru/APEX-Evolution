# Mathematical Oracle & Freeform Learning 0.2.1.1 — experimental / BLOCKED

Base b3094e41816ee50c1f37df05c9a3af960d5ac97f, PR #3. All four previous workflows 48319106688, 48319106915, 48319107169, 48319091476 completed successfully, 34 tests per workflow and exact E0. Previous 34 local tests rerun; final local suite 41/41 (7 additional). All previous source and workflows unchanged. Artistic memory recovered from PR #4 at 5c925d6e6946ae3535009cb9cd97fea1591e3ea0 and EVOLUTION cards PR #16 at c94b13dc83b407cd1a0fed18835624e091f90fa8. No merge.

## Reproduction (fresh directories)
Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, Pillow 12.3.0; Blender 5.3 RC f78a5e153839 (six archive parts verified), Cycles CPU, 2 threads. Use discovery/requirements.txt and OPENBLAS_NUM_THREADS=1.
    python -m unittest -v
    node experiments/e0.js
    python -m freeform.bench prepare out/reg regression
    python -m freeform.bench prepare out/fresh 3149875982
    python -m freeform.acquire out/acquire 3882708899
    python -m freeform.legacy_check out/reg out/fresh
For each of reg/fresh/acquire, run:
    blender -b -t 2 --python-exit-code 1 --python discovery/native.py -- "$PWD/out/reg"
    python -m freeform.bench evaluate out/reg
Replace reg with the corresponding output folder. Local evidence archive contains native meshes, PNGs, BVH ray arrays, raw reports, failed adapter trace, frozen source hashes and prior SQLite copies. No private or binary assets in GitHub. Frozen primary code hashes: bench 73d6be67f265d591c00f367795a9719a89893f6b559abc5b25fcf3efe7895a12, learn a8b63f5425a1a48170028d0dab41b7e92492d8df6e4a43aed6c50aec856d55c3, oracle b6427bfdabbd728b6f309a0de22259685a7c65f691964992be37d455b2f169ce, tests 7fb1d4ca0cd05af27375713d4406762909ad8565d600e143f6ca6241696061f0. Additional acquisition script frozen separately 84674dca47dd86b6755d25e6a0a79f2b638bd480375fdf585ca637cc244d6645. Seeds generated after local source hash, not an externally blinded benchmark. All exposed examples become regressions.

## Independent C2 witness
Derive second-derivative stencil weights 3,-8,7,-2 from exact rational Lagrange polynomials. At U=1/3, V=1/2, the polynomial part of both old analytic targets cancels exactly; sine term 0.16 sin(4*pi*u) produces absolute discrepancy 8.149946581760389 on h=1/30. Bound sine by rational Taylor series through degree 99; Machin identity verifies pi approximation within 5.821e-51 by alternating series. Conservative witness uncertainty 2.304e-45. Height perturbation <=1e-4 on each sample can change discrepancy by at most 2*(3+8+7+2)*1e-4*30^2=3.6; lower bound 4.54994658 > 0.003. Both Academy legacy cases remain FAIL despite exact analytic reconstruction. Not a global theorem for arbitrary grids. Do not replace the old gate automatically.

Complementary one-sided degree-6 Lagrange stencil checks two steps (.001,.0005), both chart axes, selected seams incl dyadic knots and three cross sections. Positive smooth controls and explicit C0/C1/C2 negative controls. Supplementary audit repeats the previous Discovery 6-point degree-5 method with nine cross samples and dyadic seams; 14/14 selected models pass that stencil (even the geometrically failing narrow case). This is distinct from the old Academy coarse estimator, which remains 0/2. Analytically, polynomial + Gaussian terms with positive widths are smooth, and additive cubic splines with simple interior knots are C2. Sampled derivative estimates are not global G2 or Class-A certificates.

## Representation study
Equal 117 fit and 96 validation observations per task. Compare bicubic, additive nested spline enrichment (levels 2/4/8, eight residual-ranked tensor basis columns per level, not formal THB), fixed RBF interpolators (four epsilon x four smoothing), nonlinear RBF (one/two anisotropic radial terms, center/width/amplitude jointly optimized with a quadratic trend and three amplitude penalties), unchanged Discovery. Select using validation max error only, never dense QA. Fit receives coordinates/values, not family or target parameters. Nonlinear fit is specialized to up to two Gaussian bumps; no arbitrary freeform claim. No full conditioning or optimization convergence certificate. All are height surfaces with known topology; inherited native verifier plus explicit coordinates and dense 121x65 reference error, no arbitrary intersection or continuous error bound.

All four historical Gaussian cases now pass native geometry and all three visual views (max vertex height error <3e-8). Previous 0/4. Mean dense max errors over those four: bicubic .18678473, additive hierarchy .04670469, fixed RBF .01016057, previous .05785481, learned radial 1.138e-15. Two historical sine cases pass new QA only; legacy failure remains. Fresh seed 3149875982: 7/8 new QA vs previous 0/8: single anisotropic 3/3, mixtures 3/3, narrow 1/2. Narrow failure dense .08957762. First fresh seed 65668262 aborted due new fixture adapter KeyError; log preserved, adapter fixed and new unit test added, re-freeze and new seed. No claim that exposed initial examples are blinded.

## Noise and acquisition
With .001 independent normal noise on each observation, 0/12 Gaussian samples meet dense error 1e-4 (noisy validation also noisy). Regularization alone not solved. Separate fresh seed 3882708899: three broad Gaussian tasks with 256 independent repeated measurements per coordinate vs one: dense 2/3 vs 0/3; native 1/3 vs 0/3. Dense errors .0000864691/.0001036914/.0000812844; first fails native depth .00107336 > .001. Increased acquisition cost 256x, assumes independent zero-mean noise; no same-budget win. Two narrow tasks compared 13x9 fit, 12x8 validation vs 25x17 fit, 24x16 validation, both 2/2 native; this is not evidence that sampling alone solves the earlier failed narrow case. Future test adaptive sampling, multistart, uncertainty, and real noise correlations.

## Native evidence and scope
Final batches: 18+24+15=57 meshes, 171 Cycles 80x80 RGBA renders, 1,094,400 BVH rays, 25.55 s native batch time excluding fit, QA and I/O preparation. First historical batch additionally rendered then repeated on final code; not double counted. Preserve prior depth <=.001, silhouette and ray IoU >=.98, normals P95 <=1 degree, dense/vertex <=1e-4, continuity <=.003. Normals are native triangle-face normals. No online visual repair or artistic evaluation; no Godot or production gate. No weight training.

Previous memory hashes unchanged (see report); no new promotion from exposed test data. New scoped evidence cards in skills/artist/evolution-freeform.md. Historic C2 Academy conflict, narrow generalization and noisy native reconstruction remain blockers. CI only tests synthetic results, not full native Blender. No automatic promotion or threshold relaxation.

Sources: https://docs.scipy.org/doc/scipy/reference/generated/scipy.interpolate.RBFInterpolator.html ; https://www.sciencedirect.com/science/article/pii/S0167839612000519 ; https://epubs.siam.org/doi/10.1137/S0036144596322507 .
