#!/usr/bin/env python3
"""Update the embedded question bank after editing bank.json.
Preserves HTML layout and original player code. Validates source media references.
"""
import json, re
from pathlib import Path
root = Path(__file__).resolve().parents[1]
bank = json.loads((root/'bank.json').read_text(encoding='utf-8'))
p = root/'index.html'; html=p.read_text(encoding='utf-8')
ids={q['id'] for q in bank['questions']}
assert len(ids)==len(bank['questions']), 'Duplicate question IDs'
for plan in bank['plans']:
    assert len(plan)==10 and len(set(plan))==10 and all(x in ids for x in plan), 'Invalid daily plan'
audio_match = re.search(r'<script type="application/json" id="audio-data">(.*?)</script>',html,re.S)
audio = json.loads(audio_match.group(1))
for q in bank['questions']:
    assert q['topic'] in bank['topics']
    if q['type']=='mcq':
        assert len(set(q['options']))==4 and 0<=q['answer']<4
    if q.get('mediaId'):
        assert q['mediaId'] in bank['media'] and q['id'] in bank['media'][q['mediaId']]['questions'], f'Invalid media reference: {q["id"]}'
    if q.get('audio'):
        assert q['audio'] in audio, f'Missing audio: {q["id"]}'
by_id={q['id']:q for q in bank['questions']}
for m in bank['media'].values():
    assert all(i in by_id and by_id[i].get('mediaId')==m['id'] for i in m['questions'])
for plan in bank['plans']:
    listening=[by_id[i] for i in plan if by_id[i]['mode']=='Listening']
    assert len(listening)==2 and listening[0]['mediaId']==listening[1]['mediaId'], 'Invalid listening pair'
    assert not any(by_id[i].get('archived') for i in plan)
new_data=json.dumps(bank,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
html,n=re.subn(r'(<script type="application/json" id="bank-data">).*?(</script>)',lambda m:m.group(1)+new_data+m.group(2),html,count=1,flags=re.S)
assert n==1, 'Bank marker missing'
p.write_text(html,encoding='utf-8');print('Updated index.html:',len(ids),'questions.')
