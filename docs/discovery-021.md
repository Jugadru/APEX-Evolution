# Adaptive Geometry Discovery 0.2.1 — experimental, NOT homologated

Base: 68e906cbd241fe839c89241aba38f4a0eededc97. All three prior CI runs 48208933872, 48208991820, 48208991949 passed; 24 tests each and exact E0 reproduction. Original source hashes match the provided checkpoint. No merge.

## Reproduction
Install pinned requirements in a local virtual environment. Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, Pillow 12.3.0, OPENBLAS_NUM_THREADS=1. Blender 5.3 RC f78a5e153839, Cycles CPU two threads.

    python -m unittest -v
    node experiments/e0.js
    python -m discovery.run out/discovery021
    blender -b -t 2 --python-exit-code 1 --python discovery/native.py -- "$PWD/out/discovery021"
    python -m discovery.visual out/discovery021

Use fresh output directory. Keep the prior SQLite checkpoint separately; no writes to it. New skill memory uses a new schema and is not a migration or replacement of the prior library. 12 training/validation episodes, 3 scoped mathematical skills, no reserved writes. Family label provided, not inferred. Records trust the internal passed flag; not a signed external evidence ledger.

## Criteria and results
Same numerical legacy thresholds (height 1e-4, continuity 0.003, mask IoU 0.98), plus dense 121x65 geometric sample audit, depth max 0.001, normal angle p95 1 degree, ray-mask IoU 0.98. Candidate selection uses 117 fit observations and 96 midpoint validation observations, more than Academy 0.2's 13 longitudinal samples; fair comparison within new workload only. Independent scalar target implementation; no arbitrary surface reconstruction or full self-intersection proof. C2 is a local one-sided sampled derivative estimate for parametric top surfaces, not a mesh smoothness certificate. Old continuity oracle remains unchanged and evaluated on both historical OOD cases.

The old C2 estimator extrapolates cubics using four samples on either side of legacy knots. Even the analytic sine references produce a second-derivative jump about 8.1499466 on the exact grid. With each vertex height error bounded by 0.0001, the maximum possible change of that estimator is 2*(3+8+7+2)*0.0001*30^2 = 3.6. Hence its lower bound is about 4.5499466 > 0.003. This is a mathematical conflict for that grid, not permission to reduce the gate. The new independent degree-5 one-sided estimate checks both parameter axes and internal knots at a smaller step. Both legacy targets are reproduced natively (maximum height error < 3e-8, all three silhouettes match, depth identical); they pass the new audit but FAIL legacy. No global promotion. A future change to the acceptance oracle must be explicit and justified.

34/34 local tests (24 preserved + 10 added). Native: 30 meshes, 90 Cycles renders, 576000 BVH rays; 15.4200 seconds. 22 total tasks: 6 train, 6 validation, 6 heldout, 2 historical regression, 2 new Gaussian OOD. Six heldout pass full new geometric+visual criteria; bicubic baseline 0/6. Selection with silhouette only 5/6, with depth/normals 6/6. All candidates pre-rendered; visual selection is retrospective, not an online feedback repair loop. Normals are triangle face normals from native BVH, not smooth shading. Two Gaussian OOD fail despite IoU >=0.98; do not promote. Historical OOD no memory lookup; harmonic search selects a known candidate family from observations, not unrestricted invention.

6 heldout: discovery 184 evaluated fits / 108.827493 ms; memory 6 fits / 4.18651 ms. Timing excludes data generation, training, QA, native rendering. Both pass all six. No full pipeline speed claim. The search tries polynomial degrees 3/5/7/9, harmonic frequencies 1..4, then greedy single-knot candidates on both axes; curvature penalty tested. Noisy validation mean max errors 0.01937414 (lambda=0), 0.01932118 (1e-6), 0.01637361 (1e-4). None meets strict 1e-4: improvement, not noisy reconstruction solved.

Scientific sources: https://docs.scipy.org/doc/scipy/reference/generated/scipy.interpolate.generate_knots.html ; https://docs.scipy.org/doc/scipy/tutorial/interpolate/smoothing_splines.html ; https://rgl.epfl.ch/publications/Vicini2022SDF . No external code copied beyond use of installed libraries. No LLM/VLM weight update, no paid APIs, no personal runner, no Godot.

CI dependencies added to inherited workflows only on this branch, retaining unit suite and E0 equality. Native evidence is local, not CI. Separate evidence archive contains raw logs, images, native mesh buffers, ray maps and SQLite.

## Post-freeze audit (supersedes the original holdout interpretation)
The first reserved cases were inspected during knot-search refinement; treat the original six as development regression, not a blinded final evaluation. After freezing the core in commit 35f1a67786a2a82de639a229b61695d4e29b73b3, generated eight new examples using seed 74209163, no change to fitter, QA, criteria or memory. Readonly SQLite SHA256 unchanged. Fresh: 6/6 known-family cases pass native geometry and three views, bicubic baseline 0/6, 184 evaluated fits without memory vs 6 with memory. Both Gaussian OOD cases fail (0/2). Silhouette and multimodal selection both 6/6 on the fresh known families; multimodal does not always select a better failed OOD candidate. 24 meshes, 72 native renders, 460800 BVH rays, 13.9982 s. These are new parameter samples from known generators, not arbitrary new topologies. All publicly exposed examples become regressions.

    python -m discovery.fresh prepare out/fresh021 out/discovery021/discovery.sqlite
    blender -b -t 2 --python-exit-code 1 --python discovery/native.py -- "$PWD/out/fresh021"
    python -m discovery.fresh evaluate out/fresh021
