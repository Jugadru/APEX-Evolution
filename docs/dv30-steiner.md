# DV30-STEINER — Intrinsic brush support with within-triangle Steiner paths (2026-12-09)

Baseline PR #4 head 8eea9f3af7306ff619b9541b27a6576df808ab1e; complementary DV24 code at 7746d6b48bb82c59ceb941a0070fde6b5cc4c400 consulted without merging. Related skills DV24/DV30/DV35. Original synthetic fixtures only.

Frozen gates: peak 35 mm, intrinsic support 230 mm, leakage <=0.001 mm, peak error <=0.05 mm, sampled normal dot >=0.8, maximum displacement error <=1 mm versus exact unfolding of the faceted developable strip; distance underestimation <=1e-8 m. Four fixed cases, including irregular seed 7301. XY/XYZ world distance, edge-only Dijkstra and enriched graphs with shared edge samples and in-face segments compared.

Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0. Oracle controls 4/4; 10/10 post-experiment report checks (including expected failures, not ten modeling successes).

| Method | Cases passing | Worst displacement error (mm) | Worst observed elapsed (s) | Max nodes/edges |
|---|---:|---:|---:|---|
| XY | 0/4 | 35.0 | — | — |
| XYZ | 0/4 | 15.14107 | — | — |
| Edge-only | 0/4 | 8.169343 | 0.01639 | 798/2273 |
| Edge subdivisions 2 | 3/4 | 1.241470 | 0.07272 | 3071/15675 |
| Edge subdivisions 4 | 4/4 | 0.414850 | 0.28414 | 7617/75866 |
| Edge subdivisions 8 | 4/4 | 0.091466 | 1.09956 | 16709/329796 |

Graph construction + distance single timings, not repeated benchmark. All graph candidates have zero leakage at original vertices, zero peak error. Subdivision 4 min sampled normal dot 0.963538. Graph distance underestimation <3e-12 mm. Subdivision 2 fails on irregular fixture. Nested refinement improves sampled displacement error in each case. Subdivision 4 is the least expensive tested passing choice, not a universal constant.

Confirmed scoped lesson: zero cross-layer leakage alone does not guarantee faithful brush shape; edge anisotropy can distort the profile. Shared edge samples and within-face segments are a viable approximation on these fixtures. Compare cost and error; retain failures. Exact unfolding only applies to the developable faceted fixture; no global self-intersection, clearance, arbitrary surface certificate, native execution or independent art review. The fourth fixture is related synthetic transfer, not a blind industrial test.

Reproduce: python experiments/dv30_steiner.py > results.json. Executed local script SHA256 b66e4f0416be5fb2793f7b2fd18dfc63b4199ed7fd5e080b99e18c909eb4fd4b; Git blob 9609b463c00688583005478cc77aae5170c50b5b. Raw local results SHA256 1fc5ac7bacd4730bf846ba4b5fdabd8a52620ab09794aa5540d56a7340fcbdfb (timings vary). Local report checks SHA256 d8e6b2d59b940d15a2ae07b078b38fd52325cffb88627807fc305b54e9defabc.

ASL transfer: DV07 for irregular constrained trims, not universal radial grids; DV05/DV10 normal-offset safety limitations; DV02/DV06/DV28 seam preservation; DV30/DV30-STEINER intrinsic brush support where needed. ASL 0.6.1 remains unimplemented here. DV26 industrial and DV29 independent review remain open. No assets or binaries published; no merge.

## Concurrent memory reconciliation
PR #4 advanced from 8eea9f3af7306ff619b9541b27a6576df808ab1e to f7ecd94200983e70c4cd21304641181f23d87684 during this experiment. Read updated ARTISTIC_MEMORY/ARTIST_SKILL, DV30-DIR, DV28-XYZ-T01 and DV30-CHART, and separate PRs #5–10 (DV24-L1, DV30-RES, DV24-T01, DV30-U-REPL, DV02-WORLD-T01, DV-PROJ-01). The distinguishing contribution is shared in-face graph paths on triangulated folded strips with an exact faceted oracle; unlike long grid stencil chords, each path stays inside a triangle. Existing #6 shows fixed-direction graph bias survives density refinement; #5/#7 show leakage alone is insufficient; #7 has a distinct 0.5 mm gate and native audit not reproduced here. The present 1 mm gate follows #5, not a relaxation of #7; worst k4 error 0.415 mm is not proof of passing #7's other criteria. #9 warns that world-space tensor comparison is needed across charts; #10 warns proximity/orientation do not imply semantic membership. Do not conflate these independent scopes. Rename provisional DV36 to DV30-STEINER to avoid colliding with numbered phases or #9's code. Keep this standalone card and exact script instead of competing for the changing root index. PR #4 remains unchanged by this PR. Reconciliation base 3b7426e368c0336f75111d28577ee2085906a258. No native, historical regression, ASL 0.6.1, DV26/DV29, or production certification.

### Latest concurrent DV36 / DV30-HEAT-T01
Read the full heat-method report at 3b7426e368c0336f75111d28577ee2085906a258. Heat FEM passed 12/12 on irregular and regular developable meshes under its own RMS, normals and leakage gates; Dijkstra 2/12. It uses a smooth-chart oracle and distinct 18 mm amplitude / 190 mm support, not the same faceted metric, sample budget or pointwise gate as this experiment. No direct ranking or claim of superiority. Next compare heat, exact chart where available, and Steiner paths on identical meshes using both maximum and RMS error, protected-region displacement, actual face normals, runtime and memory. This card is DV30-STEINER, not numbered DV36.
