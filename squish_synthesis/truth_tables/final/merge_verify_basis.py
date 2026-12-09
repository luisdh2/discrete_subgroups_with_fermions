"""Merge the S108/S216/S648 base-angle verification (lenore zx_equiv + row-check logs) into final/verify/summary.json.
Run from truth_tables."""
import json, re, os, collections
S = json.load(open('final/verify/summary_137.json'))   # verification of the per-value and Q8..D54 base-angle circuits
zx = {json.loads(l)['name']: str(json.loads(l)['result']) for l in open('final/verify/zx_equiv_tt_final.jsonl')}
row = {}
for l in open('final/verify/row_logs_basis.txt'):
    m = re.match(r'rowqz/(\S+)\.log\|(\d+) rows, ref failing (\d+), opt failing (\d+)', l.strip())
    if m: row['basis:' + m[1]] = {'quizx': (int(m[2]), int(m[3]) + int(m[4]))}
new = sorted('basis:' + d for d in os.listdir('final/stage_basis') if re.match(r'S(108|216|648)-', d))
USED = {'basis:' + d['dir'] for x in json.load(open('final/basis_table.json')).values() for d in x.values() if d['scheme'] == 'basis'}
skipped = []
for k in new:
    if zx.get(k) != 'True' and k not in row:   # unused S648 variants whose row checks were stopped
        assert k not in USED, k; skipped.append(k); continue
    if zx.get(k) == 'True': S['status'][k] = 'zx-identity'
    else:
        r = row.get(k); assert r and all(f == 0 for n, f in r.values()), k; S['status'][k] = 'rows-zx-scalar'
    if k in zx: S['zx'][k] = zx[k]
    if k in row: S['row'][k] = row[k]
print('skipped (unused, unchecked):', skipped)
assert all(k in S['status'] for k in USED)
print(len(new) - len(skipped), 'new;', len(S['status']), 'total', collections.Counter(S['status'].values()))
json.dump(S, open('final/verify/summary.json', 'w'), indent=1)
