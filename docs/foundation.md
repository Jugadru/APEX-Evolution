# Foundation 0.1

E0 reproduced: 24 train, 12 validation, 36 heldout, 12 OOD, eight configurations. Exact historical policy reproduced, including biased documentary baseline and dimension oracle. It is not an LLM benchmark. Shared reference/candidate voxelizer, integer grid, no independent implementation; OOD unsupported representation and possible clipping; side projection only sees X/Z. Prior heldout is now a public regression suite, not blind future data. Promotion E0 only requires >=2/4 validation passes with no IoU regression.

E1 implements SQLite persistence, exact family/version lookup, split guard, duplicate fingerprints, median operator, recomputed QA promotion (>=3 train, >=3 validation, all validation pass and at least one baseline fail), quarantine and deterministic failure-driven curriculum. Artist/Mathematics produce parametric descriptors; Vision renders a binary 2D mask, Critic diagnoses dimensional errors, Repair applies the oracle delta, QA compares analytic dimensions. Scope is ellipsoid/box only; the Blender probe is separate, not an integrated feedback loop. No aesthetic, topological or production certification. Split labels are trusted; relabeling heldout is not prevented by an external signed registry. Validation is small and synthetic; no independent LLM or VLM tested.

Local tests: 12/12 passed. Six heldout ellipsoid cases with a constant X bias: baseline 0/6, memory 6/6 with six attempts, external feedback 6/6 with twelve attempts, combined 6/6 with six attempts. The target dimensions are available to QA; this is a controlled calibration task. Synthetic evidence only. Native Blender 5.3 RC f78a5e153839 rendered an original ellipsoid using Cycles CPU; 482 vertices, 960 triangles, zero degenerates, dimensions within 1e-5. Godot not run.

## Research and design decisions
- VIGA (https://arxiv.org/abs/2601.11109): code-render-inspect loop; future native feedback.
- Voyager (https://arxiv.org/abs/2305.16291): versioned reusable code skills and curriculum.
- Reflexion (https://arxiv.org/abs/2303.11366), ExpeL (https://arxiv.org/abs/2308.10144), CoALA (https://arxiv.org/abs/2309.02427): episodic and procedural retrieval.
- Self-Refine (https://arxiv.org/abs/2303.17651) and CADCodeVerify (https://arxiv.org/abs/2410.05340): iterative feedback; compare against external checks.
- Huang et al. (https://arxiv.org/abs/2310.01798) and Kamoi et al. (https://aclanthology.org/2024.tacl-1.78/): intrinsic self-correction may fail; external feedback is valuable.
- RAG (https://arxiv.org/abs/2005.11401): bounded retrieval; exact lookup first, lexical retrieval later.
- DSPy/MIPRO (https://arxiv.org/abs/2406.11695): optimize instructions on separate dev/validation, not yet executed; no paid model calls.
- Next: independent mesh verifier and native multi-view generation/reconstruction; randomized errors, unseen representation, blinded reference splits, negative cases, retrieval precision and amortized cost.
