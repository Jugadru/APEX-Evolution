# Prometheus DV56–60 — Repair R01 (2026-12-10)
Research-only original synthetic components. No production promotion, merge, full vehicle, manufacturer replica, physical metrology, structural strength, CFD, independent art, or model-weight change. DV61–65 not executed. Prior archive SHA256 c7a7bc06bf64fd366146cc9059f5fc87ad14ce0798fe5c55cba6f00f85e757b1 preserved, CRC verified. Source NPZ copied unchanged.

## Evidence
- Original and adaptive triangulated inner/outer skins (excluding intentionally joining lips): 6 mm global pairwise separation, 21,233,664 pairs per shell. Integer micrometre coordinates, 6002 um threshold compensates rounding <sqrt(3) um; exhaustive integer AABB pruning, candidate separating axes verified by integer projections and integer ceiling norm. Not analytical global wall thickness.
- Static self-separation: 26 individual main/variant meshes, 394,558,352 possible face pairs, zero uncertified. Nonincident separation with 2 um bound; shared vertex/edge strict separating signs plus rounding-error bounds. Duplicate contact and shared-edge overlap controls blocked. No independent checker or per-pair witness file, all-part containment/CCD or continuous motion certificate. 
- Two 11-component revised mounting assemblies: integral perforated duct and adapter flanges, 4 smooth shank socket-head bolts, 4 unthreaded nuts, continuous gasket per assembly. Main core rings/front lip preserved; terminal lips replaced, adapter translated. 4 mm flange separation, 5 mm flanges, gasket nominal 4 mm, 6.5 mm min hole ligament, .498929 mm radial shank clearance, >52.32 mm conservative projected head/nut vs core clearance. Hex tool polygon clearance .129904 mm, insert 3 mm vs cavity 3.5 mm; 1 mm shifted shank and oversized tool rejected. No arbitrary assembly contact or solid containment proof, physical fastener function, gasket compression, stress or torque.
- Equal-budget DP station optimization, 24 axial intervals, 96 angular, 6144 quads, fixed character boundaries. 12000 evaluation samples per skin. Prior fixed feature RMS .193654/.203500 mm to .132580/.137704 mm; max .666322/.670095 mm; 6 mm separation retained. No arbitrary branching retopology or symmetric Hausdorff; standalone adaptive candidate, not installed automatically.
- Duct-only flanged LOD: baseline 12064 triangles each; GT 12 intervals ->7456, prototype initial 12 intervals failed 54 skin pair certificates. Failed evidence retained, 16-interval separately declared fallback ->8992. Both retain 744 interface vertices exactly, RMS .412394/.270521 mm, max 1.575050/1.072430 mm, 6 mm separation and static audit pass. No acceptance tolerance lowered. Not whole-assembly LOD, screen-space or runtime qualification.
- Separate thread coupon, sinusoidal single-start geometry (not ISO), major/minor radii 4/3.3 mm, pitch 1.25 mm, nut radial allowance .25 mm. Three sampled screw poses certify .05 mm separation of discrete triangles, 59,894,784 pairs each. Wrong phase analytic radial interference .45 mm. Not installed on the eight smooth assembly fasteners. No continuous screw path, torque, strength or physical fit.
- Main native Blender 5.3 RC f78a5e153839 and Godot 4.7.2 ed1daf0bf: 28/28 imports each, 128640 triangles including assembly duplicates, zero degenerates, unordered triangle incidence matched source. 35736 editable quads in separate source collection; explicit triangle export. Separate geometry-only thread coupon 2/2 imports each, 15744 triangles, zero Blender area degenerates. Four Workbench views, initial cropped exploded view corrected. 
- Native UV smart-project, UV2 copied from UV0. 28/28 main GLBs, 48 mesh occurrences, UV0/UV2/normal/tangent and material factors, zero UV2 triangles <=1e-12, zero pair overlap >1e-12 UV area, >=2px island margin at 2048, min border 6.1417px. Occupancy 7.05–68.86%, no efficiency gate claimed; per-mesh atlas, not shared assembly atlas. Godot channel audit 28/28, max normal-tangent dot .000262648, tangent length error 2.38419e-7. PBR factors only, no bake, mip-safe validation, AO, GPU FPS. Coupon excluded.
- 145/145 historical artifact verifier checks from 16 CRC-checked archives (not full regeneration), 13/13 new artifact/contract verification tests. E0/full Evolution source suite NOT_RUN. All exposed examples regression-only. No independent industrial art, physical calibration or general DV38/production closure.

## Local reproduction
APEX_Prometheus_Repair_56_60.zip 142 entries, 14189803 bytes, SHA256 aa6478b6a15d6c56808bca2c9db9ca8b70621f6262d27c71da140bf83cbe68a8, CRC and per-file SHA manifest verified. Not hosted publicly. Includes original synthetic source inputs, failed LOD candidate, protocol hashes, test scripts, results, native renders and editable sources. Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, Trimesh 4.11.1, Shapely 2.1.2. See archive README for commands; no external source code incorporated.
| File | SHA256 |
|---|---|
| separation.py | 7a3f1464a2940c52c2e66b0f143b629eac1307946b8885a8040acbcbf68b1f2f |
| static_audit.py | 3e4354a14ef9f6504e103a9e80fcefcc012beb994220621d702e2474b33ad419 |
| mounting.py | 6d405538f776122c18c71f8f20af9648273de4740c790be3392f957afabffcc1 |
| adaptive.py | 8a8ef816a34d68a2077865c88de5380f5dc8eeb7cf24f3bbe9ca589289cebb24 |
| lod.py | ba779e7da58171b30dafcc88a4f9f8b0332961f12924261d956a02eb51862250 |
| lod_repair.py | cbdd4d04bd217f2dfd66409977bbb8499ab710c62426ba96098a1ce3868cd6ab |
| thread_coupon.py | 72873a2194699fb3ed40deb0392f0de4a1394ee3f389881fe07e86eb0fbcf43e |
| glb_audit.py | 85d86809c087a69cd209dbf8ba1ea19003627c51d1fa04d294bcc0ed33c3e375 |
| native.py | 3b9c34b0026f5ac935252c679f73d6eeab666c5617aa5e57ba7176413c1e7670 |
| tests.log | d3379b5213bb4500dd47ac20c0621284e91cd952a843b8b7e057dcfab353bab6 |
| static_audit.json | 099d56f6197abaa64cc1b215f1397778d52aa6e1d03cf21d646104ad780e1878 |
| mounting.json | 15552c601f57cd32566f7c9505e8caff22238e42e4a034b557372e4eff76729d |
| adaptive.json | f78e715a37a55612e046f664487b2074c16d5e4a073e298d64af64e122f799fc |
| lod.json | 03e7e1aeb10d1c4e11e59d21a3b20814ae79d9ad11b37435dd632cbbf89c37f1 |
| glb_audit.json | 92adcef806b36e96dc5c0865d6dbb8d3d83d5a53b9f014b39f066f7c8ac4449e |
| godot_channels.json | f5eebd4166e3ed942a6685e1ef15ee2e0a232f2eaf2235bb28fa94dda4bd3d38 |

References: https://doc.cgal.org/latest/Polygon_mesh_processing/ ; https://shapely.readthedocs.io/en/latest/reference/shapely.constrained_delaunay_triangles.html . Scoped experimental gates pass; remaining production gates open. No merge.
