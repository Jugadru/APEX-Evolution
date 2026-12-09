# MP4-27 — protected crown transfer (G7.4.0, 2026-12-09)
Technical operational research only; no private geometry, photos, control coordinates, or asset binaries published. Retrieved memory at 90bf72bb00876bd3ddeeb813514630eb2de56fc4; applied G4-OPS-01/03, MP4-OPS-01/02/09/10 and DV28/SM12-06 principles. GE03/GT/Da Vinci original archives were not locally recovered, so this is methodological transfer, not imported operator code or universal representation ranking.

## Criteria and observed result
Existing G7.4 screen: mean regional IoU gain >=0.01, worst regional change >=-0.005, worst whole-view change >=-0.002. Two frozen, uncertified camera hypotheses, four supplied views; both core and possible masks; all images previously exposed. Original section criteria retained, airbox area >.008 m² and intrusion <1e-9 m². No metric or blind validation claim.

| Candidate | Mean regional gain | Worst regional | Worst whole | Sections passed, all LODs |
|---|---:|---:|---:|---:|
| A crown | .0480010 | -.0015387 | -.0001829 | 309/357 |
| B coordinated | .0545260 | -.0002512 | -.0001977 | 310/408 |
| C spline rails | .0577386 | 0 | -.0001085 | 311/408 |
| D protected crown | .0396855 | 0 | 0 | 357/357 |

A/B/C pass screen but fail cavity checks. B/C shift airbox and alter sidepods; original longitudinal section sites and corresponding translated sites both tested, with some missing original-site sections; actual intrusions also observed. Revision D deliberately selected after inspecting failures. Keep airbox and sidepods unchanged; alter cowling source crown/shoulder rails behind protected intake via compact quintic guide with zero end value/first/second derivatives. The guide's jets are not a G2 certificate for evaluated SubD surface.

D: three LODs, zero detected nonadjacent cowling self contacts, zero cowling/tyre contacts, required airbox/monocoque contact retained. Broadphase AABB sphere tree then same original expanded AABB/SAT predicates, equality with prior oracle checked for LOD2 self contact only. 5 new unit tests (3 direct, 2 report assertions), 7 auditor regressions. Godot 4.7.2: 3/3 isolated GLB imports, 12 mesh inventories and normals checked, compression enabled; 4 software diagnostic renders, in-memory cowling swap on original vehicle. Full vehicle export, global UV2, mechanical and DRS gates on revised candidate, Blender, continuous collision and independent art not run. First full contact run timed out, subsequent scoped checks completed; initial native dictionary comparison fixed by explicit integer comparison; one capture timeout retried.

## Lesson
Highest silhouette score is not necessarily best feasible shape. Protect functional cavities and evaluate the actual subdivided geometry, not just unchanged control vertices. D improves the conditional region metrics and preserves sampled cavity function; clay renders reveal a detached hump, so it fails integrated artistic intent. Do not promote; use new continuous exterior skin with recessed duct interfaces and geometric seam diagnostics in G7.4.1. No Class-A, CFD, full clearance, certified dimensions, independent artistic approval, new weight training or production claim.

Private checkpoint: APEX_Asset_Factory_Geometry_G7_4_0_MP427_transfer_candidate.zip, SHA256 54cfe30107a7a51d95f582164f4c159d81a7aebdf2fe542f839d8aa1bcd5b756, 1804 entries, 1739 prior entries byte-identical. Evidence scripts and reports under geometry_g740. No assets hosted here. Reproduce privately with study.py, section_audit.py, revision.py, contact_revision.py and README native steps. Existing G7.4 baseline unchanged.