# Geometry Learning Academy 0.2 — experimental checkpoint

Base: eba5713cb51cc9ea5bbdbdd42dfa90c56e8be5d5, Foundation workflows 48204291487 and 48204284890 successful. No merge. Original public synthetic data only.

## Reproduction

Python 3.13.5, Pillow 12.3.0 for native PNG analysis. Unit tests do not require Pillow. Blender 5.3 RC build f78a5e153839, Cycles CPU, 2 threads.

    python -m unittest -v
    node experiments/e0.js
    mkdir -p out/academy02
    blender -b -t 2 --python-exit-code 1 --python academy/native.py -- "$PWD/out/academy02"
    python -m academy.evaluate out/academy02

Use a fresh directory for each run. The evaluator refuses to overwrite an existing SQLite memory. The public fixtures now constitute a regression suite, not a future blind benchmark.

## Protocol and evidence

16 tasks: 4 training, 4 validation, 6 heldout, 2 OOD. 13 identical analytic height observations per candidate. Cubic Bezier (4 coefficients), cubic B-spline (6 coefficients, two simple interior knots), analytic reference. 48 native Blender meshes, 144 actual 80x80 RGBA renders, 21.229591576000075 s for native batch. Independent verifier reads Blender vertex/polygon buffers; checks grid, bottom, finite coordinates, edge incidence and orientation, nondegenerate fan triangles, volume, clearance, reference height. Estimates C0/C1/C2 using independent one-sided cubic reconstruction; not a Class-A certificate or proof that tessellated triangles are smooth.

Gates frozen in academy/protocol.json: height error <= 0.0001, estimated continuity jumps <= 0.003, IoU >= 0.98 in all three views. Side/front feedback; oblique reserved from candidate selection. Coordinates are synthetic units. A validation Bezier candidate with IoU >= 0.98 in every view fails height (0.03640653785887449), illustrating false approval by silhouettes alone.

24/24 local unit tests (12 prior, 12 new), 0.305 seconds. Local source blobs match the published code when separately checked. 16 training/validation episodes; one method-selection skill promoted for local cubic surfaces, no universal replacement. Heldout: baseline 3/6, memory 6/6, visual selection 6/6, QA selection 6/6, memory+QA 6/6. Policy-accounted attempts 6,6,12,9,6. All candidates were pre-rendered; counts are retrospective, not an online speedup. OOD 0/2 in all five strategies, including B-spline; no new skill promoted. Family labels known, fixed parameterization and fixed knots, small deterministic sample, no LLM/VLM, no full multivariate surface fitting, no arbitrary mesh self-intersection oracle, no UV/PBR, no Godot, no human aesthetic review. Split registry blocks direct relabeling but results are trusted internal evidence, not signed independently. No weight update.

Raw local report SHA256: 545e08312c23e4ccf29f882eaa9c2459f668972bdf57fc0488c5f5f6cf13b9ec
Native mesh JSON SHA256: d999f6c8ffc5414f8a69bc2dc6eba7cd39efc4d04f7f4458a942666394ebe979
Raw evidence delivered separately; do not infer native CI success from synthetic workflow.

References: SciPy piecewise polynomials and splines https://docs.scipy.org/doc/scipy/tutorial/interpolate/splines_and_polynomials.html ; Laurentini, visual hull concept https://scixplorer.org/abs/1994ITPAM..16..150L/abstract . Next: adaptive knot placement and representation discovery, unseen topology, genuine online feedback, normals/depth/zebra, blinded benchmarks.
