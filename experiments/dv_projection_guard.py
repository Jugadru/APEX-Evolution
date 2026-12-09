"""Synthetic same-group competing surface projection, metres. No private assets."""
import json
import math
import sys
import numpy as np

# Frozen fixture criteria: correct semantic region or explicit abstention;
# all supported queries must resolve, all unsupported queries must abstain.
# This is not a replacement for Endurance's 1 degree angular gate.
DISTANCE_LIMIT = 0.012
MIN_DOT = math.cos(math.radians(45))
CASES = (
    ('opposite_facing', 0.010, 0.008, -1, True),
    ('same_facing', 0.010, 0.008, 1, True),
    ('coincident_same_facing', 0.0, 0.0, 1, True),
    ('outside_cage', 0.040, 0.025, 1, False),
)

def run():
    # Both candidates have the same mesh/material ID, but different region IDs.
    # Points lie strictly inside each planar rectangle, so perpendicular
    # projections are analytic closest points; no edge or tessellation effects.
    x, y = np.meshgrid(np.linspace(-.4, .4, 17), np.linspace(-.3, .3, 13))
    n = x.size
    rows = []
    for name, gap, z, sign, supported in CASES:
        p = np.column_stack((x.ravel(), y.ravel(), np.full(n, z)))
        d = np.abs(p[:, 2, None] - np.array([0., gap]))
        # candidate 0 is the known intended region; ties deliberately choose 1
        # for proximity-only policies to expose lack of semantic information.
        dots = np.broadcast_to(np.array([1., float(sign)]), d.shape)
        for method in ('nearest', 'orientation', 'orientation_cage', 'region_orientation_cage'):
            eligible = np.ones(d.shape, dtype=bool)
            if method != 'nearest':
                eligible &= dots >= MIN_DOT
            if method in ('orientation_cage', 'region_orientation_cage'):
                eligible &= d <= DISTANCE_LIMIT
            if method == 'region_orientation_cage':
                eligible[:, 1] = False  # known source-region provenance, not inferred
            ranked = np.where(eligible, d, np.inf)
            pick = 1 - np.argmin(ranked[:, ::-1], axis=1)
            pick[~eligible.any(axis=1)] = -1
            correct = int(np.sum(pick == (0 if supported else -1)))
            rows.append(dict(case=name, method=method, queries=n,
                             correct=correct, wrong_region=int(np.sum(pick == 1)),
                             abstain=int(np.sum(pick == -1)), passed=correct == n))
    methods = {m: sum(r['correct'] for r in rows if r['method'] == m)
               for m in ('nearest', 'orientation', 'orientation_cage', 'region_orientation_cage')}
    assert methods['region_orientation_cage'] == n * len(CASES)
    assert methods['nearest'] < n * len(CASES)
    assert methods['orientation_cage'] < n * len(CASES)
    return dict(python=sys.version.split()[0], numpy=np.__version__,
                distance_limit_m=DISTANCE_LIMIT, min_dot=MIN_DOT,
                queries_per_method=n*len(CASES), results=methods, cases=rows)

if __name__ == '__main__':
    print(json.dumps(run(), indent=2))
