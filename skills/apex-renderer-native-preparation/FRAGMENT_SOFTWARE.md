# Static fragment workload — isolated software renderer

2026-12-10, Godot 4.7.2 / OpenGL Compatibility llvmpipe Xvfb. Four ABBA/BAAB sequences at 320x180 and 640x360; static ColorRect, same shader with 1 vs 16 sin/cos loop iterations, 15 warmups and 60 intervals per block, 960 measured frame_post_draw intervals. No hardware GPU or real PBR/GLBs.

| Resolution | Loops | p50 ms | p95 ms | p99 ms | max ms |
|---|---:|---:|---:|---:|---:|
|320x180|1|0.7195|1.0361|1.56394|4.441|
|320x180|16|1.286|1.61375|4.35317|8.061|
|640x360|1|1.3625|1.6921|1.9757|2.082|
|640x360|16|3.534|6.96005|14.79973|22.295|

Lesson: static geometry is not zero fragment workload; vary resolution and fragment complexity independently to establish sensitivity. Frame-post-draw interval includes CPU/driver scheduling, not isolated GPU execution. This cannot diagnose original static spikes or attribute them to synchronization. Test unchanged real scenes, on target hardware, with GPU timestamps and CPU traces. No merge, no promotion.
