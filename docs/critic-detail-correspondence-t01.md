# CRITIC-DETAIL-T01 — registered detail correspondence
2026-12-09. Isolated operational skill transfer from Artistic Memory DV17 (landmarks), DV26 (registered references; industrial gate open), DV30 (protect local regions) and CRITIC 0.7's eight missed details. Parent PR #4 head 7bc2479e3f2eaefd22b3fc52eeeaa52dbdaa435f; also consulted PRs #5–8. No production or weight updates.

## Frozen experiment
Python 3.13.5, standard library. Compare exact count, bidirectional nearest coverage and maximum bipartite matching on registered centers. 5 mm inclusive threshold, chosen for this fixture only, before execution; require equal counts and a feasible bijection. Missing input => INCONCLUSIVE. Four related families, eight cases each: original, reordered, jitter, relocated, missing, extra, Hall-deficient matching, absent candidate data. No fit or random seed. Reproduce: python experiments/critic_detail_correspondence.py > results.json.

## Actual results
| Method | Point fixtures | CRITIC 0.7 local transfer |
|---|---:|---:|
| Count only | 24/32 | 12/16 |
| Bidirectional nearest coverage | 24/32 | 16/16 |
| One-to-one matching | 32/32 | 16/16 |

Local transfer used existing 0.7 generator shape(category,2), GT/Endurance/Formula/Street, front-detail role registration, connected components' bounding-box centers, control, reorder, deletion of detail_front_0, translation of detail_front_0 by (0.15,0.14,0.05) m. Same threshold, reference roles fixed independently. All eight previously missed defect types reproduced across the four categories and flagged by new correspondence; not a rerun of the full 0.7 matrix or its exact old audit. Local source remains separate; no private data or meshes published. Point experiment and transfer assertions passed.
Counterexample: x reference centers 0,6,30 mm; candidate 3,30,31 mm. All centers have a neighbor within 5 mm in both directions but the first two reference centers share a single admissible candidate. No bijection exists. Nearest coverage also fails to reject an extra duplicate. Do not equate the absence of an alert with correct anatomy.
## Confirmed scoped skill
When registered semantic detail positions are available, require one-to-one correspondence in a fixed frame with explicit tolerance, preserving multiplicity. Detect missing, displaced and duplicated landmarks even when aggregate counts or nearest coverage are insufficient. Use per-region contracts; never let candidate redefine reference. This algorithm cannot identify unknown parts, verify shape/material/orientation/function, disambiguate identical nearby pieces or establish visual quality. Bounding-box centers are insufficient for nonrigid changes. Graph matching here is a feasibility test, not a minimum-cost match or unique identity certificate. The synthetic families are related, and the legacy defects exposed. No independent human labels. No new native Blender/Godot, no full historical regression, no 0.8 release. DV26/DV29, CRITIC optical and perceptual gates remain open.
## Local evidence hashes SHA-256
- detail_correspondence.py f38aa24059a856385c1590d84da0b4fced6d8af4d98c0580749449e601811cb2
- protocol.txt a54f0cf99dc5da7ca27bb0d1509cbb60a62ab3670a03a8a7185ee2d17c3dbb11
- results.json 4a6f2d7dcddbda2d896e5ba4738c3e2d658dc391997926d44e5ac8ddfdf16eec
- transfer_local.py d96cbc20531df3d5dacb098a5f94f3a88a016a0f815d3da74f1182d771a8f8b1
- transfer.json 16cbe04f897ed8041bbbadec17882ed6bc0ab1eca049423c77c38cdb84b5b92b
