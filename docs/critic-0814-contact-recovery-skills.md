# CRITIC 0.8.14 — contact-aware reconstruction (experimental, BLOCKED)
2026-12-11. Local replay of uploaded 0.8.13: 327 tests exit 0, 28.075s; 1868 hashes/1869 entries verified. Public documentation only; no private geometry or binaries.

| ID | Status | Evidence and reuse | Limits |
|---|---|---|---|
| CRITIC0814-01 | SCOPED | Enumerate all exact cross-piece AABB candidates; 1113 candidates, five improper initial contacts, faces 395/2464, 683/2496, 863/2516, 1127/2558, 2007/2664. All share two registered identities. Retain rational witnesses. | Artificial G3 damage, not original car defect; cross-piece initial scope only. |
| CRITIC0814-02 | NEGATIVE_CONTROL | Straight affine recovery fails at or after t=127/128 for all five pairs in all three cases; closing a seam only at the end is not a continuous repair. | No claim of exact time of first/last contact. |
| CRITIC0814-03 | SCOPED | First reconcile authorized seam positions, keeping protected positions exact; max displacement .341267 mm; 16462 exact static candidate checks, no improper contact, 2712 noncollapse. Three final configurations have 16424/16765/16820 static pairs and no improper contacts. | Privileged registration; first stage itself starts invalid, no full trajectory or thickness certificate. |
| CRITIC0814-04 | SCOPED | For a closed shared edge, cubic oriented-volume determinant with strict-sign rational Bernstein coefficients certifies only the shared edge can intersect. 15/15 known-pair suffix proofs, independently verified by multilinear expansion; 2712/2712 regular triangles per path. | Not a global swept certificate; coplanar and other pair types need independent proof. |
| CRITIC0814-05 | NEGATIVE_CONTROL | 63 acquisition conditions, 126 regional assessments: 100% normals, 512 vulnerability-only positions passes6/6 on 3 noisy seeds, 256/384 passes4/6 each; hybrid coverage not superior. 50% normals main fails even at768; 25% both fail. | Simulated exact positions and target normals; no real sensors, no smaller universal budget. |
| CRITIC0814-06 | SCOPED | Blender 5.3 RC f78a5e153839 and Godot 4.7.2 ed1daf0bf, six coupon GLBs read back each; 12/12 decoded triangle buffers meet prior 1um/.01deg gates. | Static geometry only; no optics, motion, UV, artistic or production certification. |
| CRITIC0814-07 | OPEN | Explicit separation of initial untangling, endpoint audit and suffix certificate. Preserve negative controls, historical thresholds and DV26/DV29/0.9 blocks. | Autonomous semantic authorization, global swept safety, partial normals, independent automotive/optical/artistic validation open. No weight changes. |

Reference concepts: Global Intersection Analysis (Baraff et al.), intersection contour minimization, IPC. Own implementation, not full library reproduction.
