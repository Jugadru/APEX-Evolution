# ASL 0.6.1-C — Functional Housing research checkpoint (2026-12-09)

Recovered artistic memory at f21fd85aaa3d5b339ce774f76012954872ca12c5 before modeling; registry base 9b748348a896648bf60937f1ac1cbbdd3382051b. Original synthetic assembly, not commercial reference or optical certification. Baseline B ZIP SHA256 f8da9bffe4798fd44cb506995d77d82235349c86742e53e2ea3028fb5971b680, 50 manifest entries verified. 100 prior tests reexecuted, 14 new verification methods (includes report checks), 10/10 Blender 5.3 RC f78a5e153839 and 10/10 Godot 4.7.2 ed1daf0bf imports, no degenerate triangles <=1e-12 m². Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, CadQuery 2.8.0, Shapely 2.1.2. No asset publication, weight changes or production promotion.

## ASL-061C-SEATING — Compact freeform lens with protected seating band
Status: SCOPED.
Evidence: Original asymmetric 410 mm polygon lens, compact interior bulges 8/6 mm, vertical 2.5 mm shell. 32300 triangles, sampled chord .065782 mm/normal 6.16145 deg; projected planar gasket seating area 2554.5808 mm², uncovered 0. Exact stored lens self-contact audit 267569 candidates, zero improper contacts.
Limits: Synthetic graph lens with polygonal boundary; vertical thickness not normal or minimum thickness certificate; static projected seating not sealing, optical or material qualification. Initial bulges redesigned.
Reuse: Protect seating by explicit support containment, check actual lower surface band coverage, test geometry error and optical/mechanical interfaces separately.

## ASL-061C-SEED-FAIL — Valid topology or curved shape alone does not guarantee seating and precision
Status: NEGATIVE_CONTROL.
Evidence: Initial compact support intruded on seating band; narrower 15/10 mm bulges failed at 3 mm grid (16.85 deg). Redesigned 8/6 mm bulges still fail 3 mm grid (9.0477 deg), pass 2 mm. Initial per-cell CDT on new planar 3-patch aperture failed boundary audit; direct patch CDT recovered 92 triangles.
Limits: Multiple design and sampling choices, not universal optimal resolution or proof of arbitrary curved trim.
Reuse: Freeze final gates, preserve failed shapes and clipping; respect interface bands and audit actual seams. Choose simplest representation appropriate to flat vs curved anatomy.

## ASL-061C-CAD — CAD cavity and static assembly interfaces with readback
Status: SCOPED.
Evidence: 8 CAD parts, 28 STEP-readback pairs zero overlap volume in OCCT; 0.2 mm pin clearances, 81.0143 mm reflector gap, intended support contacts. Oversized cup overlap 985.9646 mm³; solid-cavity and pin oversize controls, actual ray probes. Straight housing one solid, tapered candidate two solids rejected.
Limits: Static synthetic anatomy, kernel tolerances not exact universal proof; no optical beam, thermal, sealing, installation motion, real manufacture or combined mesh certificate.
Reuse: Require CAD validity and connected solids, containment/volume and positive functional gaps, distinguish intended contacts, verify STEP and mesh separately; test insertion paths before functional promotion.

## ASL-061C-ART — First functional housing prototype and remaining artistic/DSL gates
Status: PRELIMINARY.
Evidence: 100 previous + 14 new Python verification methods, 10 native imports per engine, 41548 triangles; 3 Workbench diagnostic views. Geometry exists but angular enclosure, flat body panel, simplified conical reflectors and opaque diagnostic lens are visibly preliminary.
Limits: Fixed research fixture, not generic ASL operator or optical headlamp, no independent art/DV26/DV29, production, UV/PBR/LOD or full 0.6.1 certification. Exact stored audit lens/panel only.
Reuse: Use physical interface evidence as foundation, redesign primary surfaces before adding detail, compare calibrated views and reflection flow, then generalize to declarative assembly and revalidate.

## Reproduction and scope
Local package APEX_Shape_Language_0.6.1-C_Functional_Housing.zip: 75 entries, CRC PASS, 74/74 manifest entries matched inside archive. SHA256 113dd4d85d7e2ab6d43b01b99ff02612b77acd3ac3cf284195d99a07a18ecef4. Source and evidence hashes:
- housing061c.py 7fabe227ad80eff13524a4dded36eee74398dfd514df5e318f057507b10406a4
- verify061c.py 98c33ac95134721ab16a36c947e6f4b884ff6decd13c8f48e752a60885ffcf45
- results_verified.json 13ac8370e8e4fa2e5d858f9db0fb078d19b74511d64afea03930363cc8a2f70d
- test061c_final.log 6b5fe60cd0f921fc8fe8a2439491c822d198afe800ef3786298d0c15b27a5cc5

Restore B from local package README; run historical suites, housing061c.py, exact_retry061c.py, run_native.sh, verify061c.py and render061c.py. Full driver timed out after exporting geometry; independent exact retry completed both stored meshes (panel 709, lens 267569 candidates), STEP readback and verification completed. No full deterministic replay. Retain all failed source versions and logs. Static CAD kernel overlap and projected contact do not certify arbitrary geometry or actual sealing. Full 0.6.1, 0.7 and industrial gates remain open. No model weight training. Reference anatomy: https://www.hella.com/techworld/in/technical/automotive-lighting/headlights/ ; CadQuery API https://cadquery.readthedocs.io/en/latest/classreference.html . No external geometry used.
