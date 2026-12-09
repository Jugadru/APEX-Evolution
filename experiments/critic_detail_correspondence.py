"""Scoped synthetic landmark correspondence; no autonomous semantic recognition."""
from math import dist
import json
LIMIT = .005  # metres; experiment-specific, not automotive standard

def audit(reference, candidate, limit=LIMIT):
    if reference is None or candidate is None:
        return dict(count='INCONCLUSIVE', nearest='INCONCLUSIVE', bijection='INCONCLUSIVE')
    adj=[[j for j,q in enumerate(candidate) if dist(p,q)<=limit] for p in reference]
    owner={}
    def augment(i,seen):
        for j in adj[i]:
            if j in seen: continue
            seen.add(j)
            if j not in owner or augment(owner[j],seen):
                owner[j]=i
                return True
        return False
    for i in range(len(reference)): augment(i,set())
    count=len(reference)==len(candidate)
    nearest=all(adj) and len({j for row in adj for j in row})==len(candidate)
    bijection=count and len(owner)==len(reference)
    return dict(count='PASS' if count else 'FAIL',nearest='PASS' if nearest else 'FAIL',bijection='PASS' if bijection else 'FAIL',matched=len(owner),required=len(reference),observed=len(candidate),unmatched_reference=sorted(set(range(len(reference)))-set(owner.values())),unmatched_candidate=sorted(set(range(len(candidate)))-set(owner)))

def run():
    rows=[]
    for family in range(4):
        # Related fixtures; same geometry of the matching ambiguity, distinct orientation/offset.
        def point(x):
            return (x+family*.1, .2, .3) if family%2==0 else (.2,x+family*.1,.3)
        r=[point(x) for x in (0,.006,.03)]
        cases={'control':(r,'PASS'),'reordered':(r[::-1],'PASS'),'jitter':([point(x) for x in (.001,.007,.031)],'PASS'),'relocated':([point(x) for x in (0,.006,.05)],'FAIL'),'missing':(r[:2],'FAIL'),'extra':(r+[point(.03)],'FAIL'),'hall':([point(x) for x in (.003,.03,.031)],'FAIL'),'unknown':(None,'INCONCLUSIVE')}
        for case,(q,expected) in cases.items():
            row=audit(r,q);rows.append(dict(family=family,case=case,expected=expected,**row))
    return rows

if __name__=='__main__':
    rows=run()
    print(json.dumps({'limit_m':LIMIT,'rows':rows,'correct':{k:sum(r[k]==r['expected'] for r in rows) for k in ('count','nearest','bijection')}},indent=2))
    assert all(r['bijection']==r['expected'] for r in rows)
