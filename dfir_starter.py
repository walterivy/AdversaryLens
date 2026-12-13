import argparse, json, html
from pathlib import Path
ROOT=Path(__file__).resolve().parent
RULES=[('sha256', 'missing'), ('location', 'user-writable'), ('signature', 'unsigned'), ('execution', 'unexpected'), ('change', 'unexpected'), ('parse_status', 'error'), ('destination', 'unrecognized'), ('timeline', 'conflict'), ('verdict', 'suspicious'), ('similarity', 'high'), ('subscription', 'unexpected'), ('alert', 'credential-access'), ('service', 'unexpected'), ('task', 'unexpected')]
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
