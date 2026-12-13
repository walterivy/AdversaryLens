from pathlib import Path
import json
ROOT=Path(__file__).resolve().parent
DATA=[
('incident-response','eyAMpCJ7','Evidence integrity','sha256','missing'),
('malware-persistence','gm_w8AY8','Persistence review','location','user-writable'),
('running-malware','g4yzQfd2','Process review','signature','unsigned'),
('malware-remnants','g7kiUhjy','Execution artifact review','execution','unexpected'),
('registry-forensics','e4J7HR78','Registry review','change','unexpected'),
('registry-tools','em-gCRB9','Tool export validation','parse_status','error'),
('registry-network-evidence','gkM77yvt','Network artifact review','destination','unrecognized'),
('trojan-defense','e4dBGjeQ','Timeline consistency review','timeline','conflict'),
('sandboxing','e9pvj3Yj','Sandbox report review','verdict','suspicious'),
('fuzzy-matching','eMB-h-k3','Similarity review','similarity','high'),
('wmi-malware','gQUr4Mpy','WMI artifact review','subscription','unexpected'),
('mimikatz-detection','ejMbZYP7','Credential access review','alert','credential-access'),
('smbexec-detection','dJjCC9Wn','Remote service review','service','unexpected'),
('atexec-detection','eW24N8s6','Remote task review','task','unexpected')]
def write(name,content):
 p=ROOT/name; p.parent.mkdir(parents=True,exist_ok=True)
 if p.exists(): print('Preserved:',name); return
 p.write_text(content,encoding='utf-8'); print('Created:',name)
for i,(slug,link,title,field,value) in enumerate(DATA,1):
 n=f'{i:02}'; folder=f'lessons/{n}-{slug}'
 write(f'test_data/starter/lab{n}.json',json.dumps([{'id':'baseline',field:'normal'},{'id':'review',field:value}],indent=2))
 write(f'{folder}/STARTER_LAB.md',f'''# Lab {n}: {title}\n\nReading: https://lnkd.in/{link} (destination not verified).\n\n## Objective\nReview normalized synthetic evidence and distinguish a review indicator from proof of compromise.\n\n## Exercise\nFrom the repository root run `python dfir_starter.py --lab {i}`. Inspect `test_data/starter/lab{n}.json`. Explain why the `{field}` value `{value}` triggers review. Change the review value to `normal`, rerun, then restore the fixture.\n\n## Assessment\n1. Which source artifact would establish this field in a real investigation?\n2. What benign explanation could produce the indicator?\n3. What independent evidence would corroborate it?\n\nExpected: one review finding before the edit, zero afterward. These normalized labels are educational fixtures, not raw forensic parsers or validated detection rules.\n''')
write('dfir_starter.py', '''import argparse, json, html
from pathlib import Path
ROOT=Path(__file__).resolve().parent
RULES='''+repr([(x[3],x[4]) for x in DATA])+'''
def analyze(lab, records):
    field, expected=RULES[lab-1]
    return [{'lab':lab,'id':r['id'],'field':field,'value':r[field],'status':'review'} for r in records if r.get(field)==expected]
def run(labs):
    return [finding for lab in labs for finding in analyze(lab,json.loads((ROOT/f'test_data/starter/lab{lab:02}.json').read_text(encoding='utf-8')))]
def main():
    p=argparse.ArgumentParser(); g=p.add_mutually_exclusive_group(required=True); g.add_argument('--all',action='store_true'); g.add_argument('--lab',type=int,choices=range(1,15)); p.add_argument('--report',choices=['html','json']); a=p.parse_args()
    findings=run(range(1,15) if a.all else [a.lab]); result=json.dumps(findings,indent=2); print(result)
    if a.report:
        path=ROOT/'reports'/('starter_report.'+a.report); path.parent.mkdir(exist_ok=True)
        path.write_text(result if a.report=='json' else '<!doctype html><meta charset="utf-8"><title>DFIR starter report</title><h1>Synthetic evidence review</h1><pre>'+html.escape(result)+'</pre>',encoding='utf-8'); print('Report:',path)
if __name__=='__main__': main()
''')
write('tests/test_dfir_starter.py','''import unittest
from dfir_starter import analyze, run, RULES
class StarterTests(unittest.TestCase):
    def test_each_lab(self):
        for lab,(field,value) in enumerate(RULES,1):
            with self.subTest(lab=lab):
                self.assertEqual(len(run([lab])),1)
                self.assertEqual(analyze(lab,[{'id':'clean',field:'normal'}]),[])
    def test_all(self):
        self.assertEqual(len(run(range(1,15))),14)
''')
write('.github/workflows/dfir-starter.yml','''name: DFIR starter tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.12'
      - run: python -m unittest discover -s tests -p test_dfir_starter.py -v
''')
write('STARTER_GUIDE.md','# DFIR starter curriculum\n\nRun `python dfir_starter.py --all --report html`. Read each STARTER_LAB.md in lessons. These exercises use normalized synthetic labels, not real malware detection. Existing modules remain independent.\n')
print('Starter build complete. Existing files preserved.')
