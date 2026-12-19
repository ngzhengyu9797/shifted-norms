from pathlib import Path
from hashlib import sha256
import json,ast,sys
ROOT=Path(__file__).resolve().parents[2]
A=json.loads((ROOT/'first-pass/outputs/local_orders.json').read_text())
B=json.loads((ROOT/'second-pass/supplied/research/local-orders/root_log.json').read_text())
by={(a['population'],a['seed'],a['position']):a for a in A}
ct=0
for b in B:
 a=by[b['group'],b['seed'],b['pos']]
 l=next(x for x in a['local'] if x['p']==b['p']);assert l['v_D']==b['exponent']
 for side in ['f','g']:
  aa=sorted((v['root_mod_p'],v['order'],v['hensel'][-1]['root'],v['hensel'][-1]['value']//b['p']**v['order']) for v in l[side])
  bb=sorted((v['root'],v['valuation'],v['lift'],v['first_nonzero_digit']) for v in b[side]);assert aa==bb;ct+=len(aa)
print('Independent first-pass vs supplied log:',len(B),'incidences',ct,'local orders, roots, lifts and digits all match')
R=ROOT/'second-pass/replay/tree/research'
for fn in ['local-orders/root_log.json','prior-audit/shift_data.json']:
 a=(R/fn).read_bytes();b=(ROOT/'second-pass/supplied/research'/fn).read_bytes();assert a==b
 print(fn,'byte-identical reproduction',sha256(a).hexdigest())
# all rows of retained solver log checked, not just headlines
sup=ROOT/'second-pass/supplied/research/prior-audit'
fresh=ROOT/'second-pass/pinned_replay_regen.jsonl'
if fresh.exists():
 a=list(map(json.loads,(sup/'pinned_replay.jsonl').read_text().splitlines()));b=list(map(json.loads,fresh.read_text().splitlines()))
 assert len(a)==len(b)==12
 for x,y in zip(a,b):
  for z in [x,y]: z.pop('cpu_s')
  assert x==y
 print('Twelve pinned original-Karatsuba solves reproduced; all non-timing fields identical')
a=(sup/'full_adjugates.txt').read_text().splitlines();b=(ROOT/'second-pass/full_adjugates_replay.txt').read_text().splitlines();assert b[-1]=='EXIT 0';b=b[:-1]
assert len(a)==len(b)==8
for x,y in zip(a,b): assert x.split(' seconds')[0]==y.split(' seconds')[0]
print('Four full-adjugate solves reproduced; all non-timing fields identical')
# check every supplied research file hash, using the retained source manifest
base=ROOT/'second-pass/supplied/research';ct=0
for line in (base/'SHA256SUMS').read_text().splitlines():
 h,name=line.split(maxsplit=1);assert sha256((base/name).read_bytes()).hexdigest()==h;ct+=1
print('Upstream research manifest verified:',ct,'files')
print('Done')
