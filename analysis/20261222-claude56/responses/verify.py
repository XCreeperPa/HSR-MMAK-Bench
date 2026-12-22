from pathlib import Path
import json,csv,hashlib,collections
from scoring.original_scoring import evaluate_points,inside_head
p=Path(__file__).resolve().parent
def table(name):
 return list(csv.DictReader((p/name).open(encoding='utf-8-sig')))
for line in (p/'SHA256SUMS.txt').read_text('utf8').splitlines():
 digest,name=line.split('  ',1)
 assert hashlib.sha256((p/name).read_bytes()).hexdigest()==digest,name
qs={x['id']:x for x in json.loads((p/'questions.json').read_bytes())}
refs={x['question_id']:x['reference'] for x in json.loads((p/'reference-answers.json').read_bytes())}
rows=[json.loads(x) for x in (p/'answers.jsonl').read_text('utf8').splitlines()]
scores={x['id']:x for x in table('scores.csv')}
exps={x['experiment_id']:x for x in table('experiments.csv')}
times=table('timing.csv')
key=lambda x:(x['experiment_id'],x['question_id'])
assert len(rows)==len(times)==len(set(map(key,rows)))==1365
assert list(map(key,rows))==list(map(key,times))
assert len(scores)==len(exps)==65 and set(scores)=={e['score_id'] for e in exps.values()}
assert collections.Counter(e['group'] for e in exps.values())==dict(closed=59,player=5,open=1)
counts=collections.Counter()
for a,t in zip(rows,times):
 i,qid=key(a);q=qs[qid];ref=refs[qid];e=exps[i];s=scores[e['score_id']]
 assert q['bank_version']==a['bank_version'] and q['module']==a['module'] and q['score']==a['max_score']
 assert t['delivery_incomplete']==('' if a['delivery_incomplete'] is None else str(a['delivery_incomplete']))
 pts=a['annotations'] or [];why=a['reasons'] or {}
 counts[a['status']]+=1
 if a['status']!='valid_answer':
  assert a['status'] in ('explicit_abstention','not_submitted','technical_failure','request_timeout','output_failure')
  assert not pts and not (a['answer'] or {}).get('selected_options')
  raw=rev=0
 elif q['module']==1:
  assert pts and pts==a['answer']['annotations']
  raw=evaluate_points(ref['targets'],pts)['score'];rev=0
  for target in ref['targets']:
   l,u,r,b=target['body_region_rectangle']
   rev+=max([0]+[1 if inside_head(m['x'],m['y'],target['head_region']) else .5 if l<=m['x']<=r and u<=m['y']<=b else 0 for m in pts if m['character_id']==target['character_id']])
  counts[e['group']+' points']+=len(pts)
  counts[e['group']+' missing point reasons']+=sum(not m.get('reason','').strip() for m in pts)
 else:
  sel=a['answer']['selected_options']
  assert len(sel)==1 and sel[0] in 'ABCD'
  raw=rev=q['score'] if sel==ref['correct_options'] else 0
  counts[e['group']+' choices']+=1
  counts[e['group']+' missing option reasons']+=sum(not why.get(k,'').strip() for k in 'ABCD')
 assert raw==a['original_score'] and rev==a['analysis_score']==float(s['Q'+qid[-2:]]),(i,qid,raw,rev)
for i,e in exps.items():
 ss=scores[e['score_id']];rs=[x for x in rows if x['experiment_id']==i]
 assert len(rs)==21 and sum(a['status'] in ('valid_answer','explicit_abstention') for a in rs)==int(ss['submitted'])
 assert sum(x['original_score'] for x in rs)==float(e['original_total'])
 assert sum(x['analysis_score'] for x in rs)==float(ss['score'])==float(e['analysis_total'])
 assert all(ss[k]==e[k] for k in ['group','model','effort','host','seconds','submitted'])
 for m,k in enumerate(['annotation','music','image','video'],1):
  assert sum(x['analysis_score'] for x in rs if x['module']==m)==float(ss[k])
 assert float(ss['score'])-float(ss['music'])==float(ss['nonmusic'])
print('PASS',dict(counts))
