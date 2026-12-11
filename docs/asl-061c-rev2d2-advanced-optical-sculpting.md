# ASL 0.6.1-C REV2-D2 — Advanced Optical Sculpting (2026-12-11)

Research only; no production assets, merge, full vehicle or model-weight update. D1 and C2C archives verified intact: 63+158 SHA-256 entries, CRC pass. D1 SHA256 320aa476128c37ea2501190d4fe325308bf9ef4924c74ea95b4451dfb2a8cae9; C2C SHA256 58b38527cbbfa06c3d85cc95680c517d31ec6c44cd71e8dca2a78985efd67e28. Local D2 archive SHA256 d92bccd3a4517268a4583ecd07f1f105078b3980565ad08992a1133a9433208f, 87 hashes and CRC verified (88 entries). 214 historical methods rerun, 12 new optics unit tests + 9 report contracts pass. Historical full optimization and every native historical suite not rerun. Blender 5.3 RC f78a5e153839, Godot 4.7.2 ed1daf0bf; Python 3.13.5.

## ASL-061CR2D2-ADAPT — Radial normal-angle sampling
SCOPED. 726 configurations; 18944+17952=36896 triangles vs 50176 D1, -26.47%. Internal 1.90deg guard band, original 2deg retained. 1408 adaptive Blender rays including historical directions, all hit, max fresh holdout 1.727deg. Closed oriented, zero degenerates, nominal cup clearance 3.944/3.555mm. Earlier looser cone-of-normal estimate fails to select an eligible candidate. Not a general adaptive 3D topology algorithm; no actual mounting.

## ASL-061CR2D2-CONE — Exact continuous reflected-direction bound on a stored triangle
SCOPED. For constant face normal n and d=p-source, R=(n.n)d-2(d.n)n is linear in p. Cone Rz>0, 1000000(Rx²+Ry²)<=1218 Rz² is convex and stricter than 2deg. Exact integer predicates after conversion of stored binary values to common denominator. 17920 reflective faces each original/default/uncompressed Godot; 161280 vertex predicates, all pass. Coarse D1 and +1mm source shift fail. Certifies conditional direction on reflective planar faces, not ray coverage, finite source, complete optical path, mesh contacts, C2C freeform fairing or manufacturing.

## ASL-061CR2D2-LED — Separate analytic approximation from absolute beam spread
SCOPED. Two cubic/coupled asymmetric graph fixtures plus two adaptive paraboloids. 512 independent reserved triangle raycasts, max Blender/Python divergence .00162deg; asym approximation max 1.58deg, absolute beam exceeds 2deg. 25 source positions on 1x1mm square, 6400 aimed rays, zero misses, absolute max 6.0004deg. Conditional aimed rays, not Lambertian flux or prescribed distribution optimization; asym shape not D1 replacement. Use target-distribution objectives and reserved emitter/view samples.

## ASL-061CR2D2-TIR — Unfolding oracle for a rectangular light guide
SCOPED. 2048 Python paths vs analytical unfolding max error 1.36e-14mm, 256 Blender BVH paths max error 2.40e-5mm vs .001mm. Critical angle 42.155deg for assumed n=1.49, leakage control below critical passes. Initial native self-hit documented; start offset 1e-4mm instead of 1e-5mm; no tolerance change. Godot import 12 triangles, zero degenerate; no optical path in Godot, no curved guide, loss/extraction/dispersion.

## ASL-061CR2D2-LENS — Allocate mesh resolution by optical sensitivity
SCOPED. Spherical biconvex fixture, 128 ray Blender sample: 128x96 .5343mm FAIL; 192x96 .5264mm FAIL; 256x96 .5232mm FAIL; 128x144 .376743mm PASS vs .5mm. 73728 triangles, high cost. Analytic focus variation ~5.90mm across aperture; native skew .234mm. Native Godot geometric readback 73728 triangles, zero degenerates, no optical readback. Same sample reused for selecting resolution; no fresh independent lens holdout. Parallel plate Snell 161 rays max error 6.52e-14deg. Do not promote.

## ASL-061CR2D2-COMPRESS — Absolute optical bound and cross-engine agreement are distinct
NEGATIVE_CONTROL. Godot Geometry3D meters: 256 misses. Scaled default: 256 hits, .102315deg difference FAIL vs .05deg, despite exact cone PASS. Uncompressed .001702deg PASS. Decoded 36896 triangles bijective by nearest vertex correspondence; max vertex displacement default .001001mm, uncompressed .00000562mm. Centering local coordinates did not fix default. Do not confuse absolute 2deg gate with .05deg cross-engine gate; preserve default failure.

## ASL-061CR2D2-ASSEMBLY — Declarative fixture contracts do not imply an assembled headlamp
PRELIMINARY. Guide/lens schema rejects wrong units, invalid dimensions, duplicate IDs, invalid mount and intersecting lens surfaces. All mounts unresolved; no full assembly/physical clearance/thermal/regulatory/independent art. C2C continuous fairing and Blender OBJ transport failures remain open; 0.7 blocked.

Reproduction in local D2 package: adaptive.py, native.py, independent_d2.py, optics.py, native_anatomy.py, Godot scripts, exact_cone.py, decoded_metrics.py, test_d2.py, history logs and README. No binaries or assets uploaded to this repository.
