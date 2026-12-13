"""Offline planning checks only. No cloud client, science data or scheduler."""
from pathlib import Path
import csv,json,argparse,subprocess,re,math
from decimal import Decimal as D
ROOT=Path(__file__).resolve().parents[1]
REG=ROOT/'registry'
rates={'cpu':D('0'),'t4':D('0.000150'),'l4':D('0.000206')}
common=2*D('0.0000131')+8*D('0.00000222')
def require(x,msg):
    if not x: raise SystemExit('BLOCKED: '+msg)
def stages():
    with (REG/'experiments.csv').open(encoding='utf8') as f:
        return list(csv.DictReader(f))
def check():
    rows=stages()
    require([r['id'] for r in rows]==[f'E{i:02}' for i in range(14)],'bad stage order')
    require(len((ROOT/'Protocol.md').read_text().split('\n---\n'))==14,'protocol section count')
    require(sum(json.loads((REG/'tokens.json').read_text()).values())==60000,'token sum')
    cap=0
    cost=D(0)
    for r in rows:
        c=int(r['usd'])
        minutes={p:int(r[p+'_minutes']) for p in rates}
        require(c>=0 and min(minutes.values())>=0,'negative limits')
        expected=sum((rates[p]+common)*60*n for p,n in minutes.items())
        require(expected<=c,r['id']+' time exceeds compute cap')
        cap+=c
        cost+=expected
        print(f"{r['id']}  profile cost at time limit {expected:.4f}  stage cap {c}")
    require(cap==24 and cap+8+8==40,'spend allocation')
    print(f"Time envelope USD {cost:.4f} before overhead. Stage caps {cap}, overhead 8, unused 8.")
    print("Structural checks only. No permission to run. Billing, data and approvals unverified.")
def precision(a):
    require(all(math.isfinite(v) and v>=0 for v in (a.pooled_sd,a.time_sd)), 'invalid SD')
    require(a.time_hosts>=15,'chronological development slice too small')
    s=max(a.pooled_sd,a.time_sd)
    require(s>0,'investigate zero variability')
    n=max(40,math.ceil(D('7.85')*(D(str(s))/D('0.010'))**2))
    print('Minimum H hosts:',n)
    require(a.h_hosts>=n,'insufficient precision')
    require(math.isfinite(a.dev_mean) and a.dev_mean<=-0.010 and 3<=a.favorable<=5,'development gate failed')
    print('Numerical E06 criteria met. Separate eligibility and authorization checks still required.')
def pages(path):
    p=Path(path).resolve(strict=True)
    out=subprocess.check_output(['pdfinfo',str(p)],text=True,env={**__import__('os').environ,'LC_ALL':'C'})
    m=re.search(r'^Pages:\s+(\d+)',out,re.M)
    require(m and 1<=int(m[1])<=14,'unknown or excessive page count')
    print(m[1],'pages. Check typography, captions, supplement absence and journal limits manually.')
if __name__=='__main__':
    arg=argparse.ArgumentParser(description=__doc__)
    sub=arg.add_subparsers(dest='cmd',required=True)
    sub.add_parser('check')
    sub.add_parser('stage').add_argument('id',choices=[r['id'] for r in stages()])
    sub.add_parser('pages').add_argument('path')
    pre=sub.add_parser('precision')
    for k in ('pooled_sd','time_sd','time_hosts','h_hosts','dev_mean','favorable'):
        pre.add_argument('--'+k.replace('_','-'),required=True,type=int if k in ('time_hosts','h_hosts','favorable') else float)
    a=arg.parse_args()
    if a.cmd=='check':check()
    elif a.cmd=='pages':pages(a.path)
    elif a.cmd=='precision':precision(a)
    else:
        row=next(r for r in stages() if r['id']==a.id)
        print(json.dumps(row,indent=2))
        print('NOT AUTHORIZED. Read indicated protocol sections before work.')
