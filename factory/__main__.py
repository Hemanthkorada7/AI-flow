import argparse, json, re, pathlib, datetime, os
ROOT=pathlib.Path(__file__).resolve().parents[1]
ROLES={'P00':'Orchestrator','P01':'Discovery','P02':'Architecture','P03':'Design','P04':'Backend','P05':'Application','P06':'Integration','P07':'QA','P08':'Release','P09':'Maintenance'}
def now(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def project(name):
    if not re.fullmatch(r'[a-z0-9][a-z0-9-]{0,62}',name): raise ValueError('Use a lowercase slug')
    return ROOT/'projects'/name
def save(p,d):
    tmp=p.with_suffix('.tmp'); tmp.write_text(json.dumps(d,indent=2)+'\n',encoding='utf-8'); os.replace(tmp,p)
def load(p): return json.loads(p.read_text(encoding='utf-8'))
def validate(d):
    tasks=d['tasks']; ids={t['id'] for t in tasks}; assert len(ids)==len(tasks),'Duplicate IDs'
    by={t['id']:t for t in tasks}; visiting=set(); done=set()
    def walk(i):
        assert i in by,f'Unknown dependency {i}'
        assert i not in visiting,f'Cycle at {i}'
        if i in done:return
        visiting.add(i)
        for j in by[i]['depends_on']: walk(j)
        visiting.remove(i); done.add(i)
    for t in tasks:
        assert t['role'] in ROLES and t['status'] in ('BACKLOG','IN_PROGRESS','BLOCKED','COMPLETED'),t
        assert t['acceptance'], 'Missing acceptance criteria'
        walk(t['id'])
        if t['status'] in ('IN_PROGRESS','COMPLETED'): assert all(by[x]['status']=='COMPLETED' for x in t['depends_on']),f'Unmet dependencies: {t["id"]}'
        if t['status']=='COMPLETED': assert t.get('evidence'),'Missing evidence'
    return by
def task(i,role,title,deps,acceptance):return dict(id=i,role=role,title=title,depends_on=deps,acceptance=acceptance,status='BACKLOG',evidence=[])
def main():
    p=argparse.ArgumentParser(); sub=p.add_subparsers(dest='cmd',required=True)
    a=sub.add_parser('init'); a.add_argument('slug'); a.add_argument('--idea',required=True)
    for c in ['status','next','validate','prompt','claim','complete','import-plan']:
        a=sub.add_parser(c); a.add_argument('slug')
        if c in ['prompt','claim','complete']:a.add_argument('task')
        if c=='complete':a.add_argument('--evidence',required=True,action='append')
        if c=='import-plan':a.add_argument('file')
    a=sub.add_parser('validate-all'); args=p.parse_args()
    if args.cmd=='validate-all':
        for f in (ROOT/'projects').glob('*/tasks.json'):validate(load(f)); print('OK',f.parent.name)
        return
    dpath=project(args.slug); f=dpath/'tasks.json'
    if args.cmd=='init':
        dpath.mkdir(parents=True,exist_ok=False); (dpath/'IDEA.md').write_text(args.idea+'\n',encoding='utf-8'); (dpath/'handover').mkdir(); (dpath/'handover'/'.gitkeep').touch()
        for n in ['PROJECT_STATE','REQUIREMENTS','ARCHITECTURE','DECISIONS','TEST_RESULTS','RELEASE_NOTES']:(dpath/(n+'.md')).write_text('# '+n+'\n\nPending.\n',encoding='utf-8')
        save(f,{'tasks':[task('DISC-001','P01','Discover and approve requirements',[],['Requirements and acceptance criteria recorded; user approval recorded']),task('PLAN-001','P02','Design architecture and task graph',['DISC-001'],['Architecture and plan reviewed; implementation task JSON prepared'])]}); print(dpath); return
    d=load(f); by=validate(d)
    if args.cmd=='validate':print('OK');return
    if args.cmd=='import-plan':
        assert by['PLAN-001']['status']=='COMPLETED','Complete approved planning first'
        incoming=load(pathlib.Path(args.file))['tasks']; assert all(t['status']=='BACKLOG' for t in incoming),'New tasks must start BACKLOG'; d['tasks']+=incoming; validate(d); save(f,d);return
    ready=lambda t:t['status']=='BACKLOG' and all(by[i]['status']=='COMPLETED' for i in t['depends_on'])
    if args.cmd in ('status','next'):
        for t in d['tasks']:
            if args.cmd=='status' or ready(t):print(t['id'], 'READY' if ready(t) else t['status'],t['role'],t['title'])
        return
    t=by[args.task]
    if args.cmd=='prompt':
        print((ROOT/'prompts'/'MASTER.md').read_text()); print((ROOT/'prompts'/(t['role']+'.md')).read_text()); print('\nPROJECT:',args.slug,'\nTASK:',json.dumps(t,indent=2)); print('\nRead project documents and dependency handovers.');return
    if args.cmd=='claim':assert ready(t),'Task not ready';t['status']='IN_PROGRESS'
    if args.cmd=='complete':assert t['status']=='IN_PROGRESS','Claim first';t['evidence']=args.evidence;t['status']='COMPLETED'
    t['updated_at']=now();validate(d);save(f,d)
if __name__=='__main__':main()
