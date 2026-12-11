# REV17 — adaptive directional filtering and one-car long control

2026-12-11; experimental, not promoted. Three REV10 archives, REV16 and spatial REV17 verified; Godot 4.7.2 ed1daf0bf, Mesa llvmpipe, pinned ABI hashes. All six original GLB and reconstructed tail/coverage hashes reverified after rendering. No source assets published.

## Directional filtering
After previous rejected 4x4 quadrature and coverage-only ablations, combine determinant-derived minor singular value, adaptive two-axis sampling (up to 8x2), and a smoothstep(1,2,wanted) transition from isolated albedo sampling to coverage-aware albedo. The blend endpoints follow existing mip-level boundaries, not per-vehicle tuning. Optional roughness heuristic from length of sampled mean normal (inspired by normal-variance literature, not full Toksvig/LEAN) yielded no gate improvement on 2012 LOD1 and was omitted in selected candidate. Preserve original ORM/RG8 and separable qualified shader. The selected code was unchanged across the six GLBs.

Fresh original 100/108 PBR -> candidate 108/108 (MAE <=8, P95 <=32 unchanged; max MAE 5.538085845778154 and max P95 32). Critical cross scale4/view1 P95 2012-1 43->31, 2012-2 40->32, GT-1 39->30, GT-2 33->24, Endurance-1 44->32, Endurance-2 37->29; two additional old self failures also pass. Candidate A/A 324/324 identical PNGs, 270/270 nonlit comparisons to fresh original exact. However both original freshly rerendered and candidate have only 216/270 archived nonlit exact (54 pure images differ). Fresh control isolates this from candidate changes, but cause of historical drift unproven; archive gate remains FAIL, no baseline substitution. No mixed candidate scenes, ReflectionProbe, spatial replay or performance proof for this shader; prior gates remain mandatory. No physical GPU.

## Grid1 long ABBA/BAAB
8 runs, 120 frames/mode, 1920 total samples, 16/16 PNGs exact, hierarchy intact. Both named backend configs use node route, zero native cache calls. Moving P95 pooled 39.916 vs 42.838 ms; static 42.704 vs 45.714. Same-route variability control, not causal C++ performance comparison. Grid5 previous long complete, 10/20/40 long balanced outstanding. No native concurrency proof. REV15 missing; CI provenance mismatch unchanged. No merge, promotion or AGL-003.4.

Evidence delta local only: APEX_AGL-003.3_REV17_filtragem_adaptativa_evidencias.zip SHA256 2905ea0be49cf1f2db25a8b233fba2f2dfeb414a73c08053343519d28199d94a; 1142 manifest files verified, CRC OK. Includes source shaders, capture logs, audits, reproducible commands and raw timings.
