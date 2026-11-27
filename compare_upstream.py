"""Compare the proposed vectors against the actual pinned upstream JSON file.
Usage: python compare_upstream.py /path/to/upstream/recovery-classes-vectors.json
The pinned Git blob ID authenticates the comparison input, not its semantics.
"""
import hashlib, json, sys
from pathlib import Path
if len(sys.argv)!=2: raise SystemExit(__doc__)
proposal=json.loads(Path(__file__).with_name('recovery-classes-vectors.d5.json').read_text())
raw=Path(sys.argv[1]).read_bytes()
sha=hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()
if sha!=proposal['upstream_vector_blob']: raise SystemExit(f'Wrong upstream blob: {sha}')
upstream=json.loads(raw)['cases']; ids={x['case_id'] for x in upstream}
assert len(upstream)==len(ids)==20
seen=set(); new=0
for c in proposal['cases']:
    related=set(c['related_upstream_case_ids']); assert related<=ids, (c['case_id'],related-ids)
    assert c['case_id'] not in ids
    seen|=related
    if not related: new+=1
    print(c['case_id'], '->', '; '.join(sorted(related)) or '(no direct crosswalk)')
print(f'{len(upstream)} upstream cases; {len(proposal["cases"])} proposed cases; {new} without direct crosswalk')
print('Upstream cases without direct crosswalk (not coverage claims):')
for name in sorted(ids-seen): print(' ',name)
