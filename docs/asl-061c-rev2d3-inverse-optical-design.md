# ASL 0.6.1-C REV2-D3 — Inverse Optical Design (2026-12-11)
Research only. Immutable C2C/D1/D2 ZIP manifests 158/63/87 verified. Python 3.13.5, Blender 5.3 RC f78a5e153839, Godot 4.7.2 ed1daf0bf. 235 prior test methods rerun, D2 exact_cone.py rerun, 11 new evidence-contract tests pass. Not complete historical native or optimization replay.

## ASL-061CR2D3-INVERSE — extended Lambertian source and inverse marginal design
SCOPED. Finite square 1 mm source, 8192 development/32768 heldout cosine-weighted rays; quadratic asymmetric surface optimized against 19 quantiles per angular axis. Heldout error 1.5356396 -> .3420219 deg, capture .7201233 -> .7184448. Independent numerical root 384 rays max angular coordinate discrepancy 2.68e-12 deg. No complete 2D intensity, occlusion, Fresnel, native mesh validation or regulatory claim; not replacement for collimated D2.

## ASL-061CR2D3-METER — scale-relative ray intersection
SCOPED. GDScript relative determinant Moller-Trumbore, source-relative coordinates in meters. Original default compressed mesh 512/512 hits (256 old +256 fresh), but max cross-engine error .128619 deg FAIL vs .05. Do not conflate alternate kernel with repair of Geometry3D implementation.

## ASL-061CR2D3-TILE — compressed spatial partition
SCOPED. 240 tiles at 4mm XY centroids, 36896 triangles unchanged, default compression true in sense force_disable_compression=false. 512/512 rays, max direction difference .015341 deg, max absolute 1.722600 deg. Exact integer cone pass on all 17920 reflective faces and bijection of all original triangles. Raw original compressed comparison FAIL preserved. New duplicated seams differ up to .000142314mm; not watertight/combined safety/production solution. Tile count may increase submission overhead.

## ASL-061CR2D3-SEAM — quantized split vertices
NEGATIVE_CONTROL. 2800/2774 original position IDs have disagreeing copies in compressed tiles. Optical angular PASS is not sufficient for geometric assembly safety. Investigate common quantization lattice or topology-guided weld with independent verification.

## ASL-061CR2D3-ASPHERE — constant optical path
SCOPED. Plano-aspheric rear constant optical path n*z+sqrt(r²+(F-z)²)=C, 256 reserved analytic rays, spherical focal spread 5.87145mm vs 7.82e-14mm, independent numerical root max 5.04e-13mm. Native mesh 43200 triangles vs D2 73728, 256 fresh rays r=2..9.8mm max focal error .42433mm; near-axis .761504mm FAIL. Godot geometry import zero zero-area faces; no Godot refractive ray trace. No manufactured lens certification.

## ASL-061CR2D3-AXIS — focal sensitivity
NEGATIVE_CONTROL. First candidate 27840 triangles, near-axis 3.19309mm FAIL. Geometric radial spacing reduces failure but .761504mm persists; avoid declaring global focal precision based on excluding near-axis samples. Fixed .5mm threshold.

## ASL-061CR2D3-THB — two-level tensor cubic truncation
SCOPED. 121 coarse,361 full fine,145 THB active basis, 2048 independent points. Partition error 4.44e-16, coarse field reproduction 6.66e-16, derivative partition 7.11e-15. Non-truncated negative error .859737. Basis experiment only, no THB optical optimization or C2C continuous proof.

## ASL-061CR2D3-CURVED — annular TIR and extraction prism inclination
SCOPED. 256 equatorial analytic annulus paths,6144 bounces, angular difference 7.75e-9rad vs invariant chord angle, radial drift 1.27e-8mm. Tilts 0/15/25 retain TIR,35/45 transmit for chosen incidence. No 3D curved guide, actual microprism geometry, flux or native optical validation.

Assembly and physical mounts unresolved, C2C continuous fairing, Blender OBJ normal transport, near-axis focus, raw Godot Geometry3D, quantized seam safety and independent art remain blocked. No assets published, no vehicle, no merge or 0.7 promotion.