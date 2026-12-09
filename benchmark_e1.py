"""Reproduce the E1 synthetic transfer benchmark."""
from evolution import *
from test_evolution import task
from pathlib import Path
import tempfile, time
with tempfile.TemporaryDirectory() as tmp:
    m=Memory(Path(tmp)/'memory.sqlite')
    for i in range(6): m.record(task(i,'train' if i<3 else 'validation'))
    assert m.promote('ellipsoid','v1')
    m.close()
    m=Memory(Path(tmp)/'memory.sqlite')
    o=Orchestrator(m)
    report={}
    for mode,mem,fb in [('baseline',False,False),('memory',True,False),('external',False,True),('combined',True,True)]:
        t0=time.perf_counter()
        rows=[o.run(task(i,'heldout'),mem,fb) for i in range(6,12)]
        report[mode]={'pass':sum(r['final']['pass'] for r in rows),'first_pass':sum(r['first']['pass'] for r in rows),'attempts':sum(r['attempts'] for r in rows),'visual_iou':sum(r['visual_iou'] for r in rows)/len(rows),'wall_ms':(time.perf_counter()-t0)*1000}
    m.close()
    print(json.dumps(report,indent=2))
