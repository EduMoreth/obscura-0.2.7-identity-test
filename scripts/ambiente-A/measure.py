import subprocess,time,os,sys,statistics,json
def tree(pgid):
    tot=0
    for p in os.listdir('/proc'):
        if not p.isdigit():continue
        try:
            if os.getpgid(int(p))!=pgid:continue
            for l in open(f'/proc/{p}/smaps_rollup'):
                if l.startswith('Pss:'):tot+=int(l.split()[1]);break
        except Exception:pass
    return tot
def run(cmd):
    t=time.perf_counter()
    p=subprocess.Popen(cmd,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,start_new_session=True)
    peak=0
    while p.poll() is None:
        peak=max(peak,tree(p.pid));time.sleep(0.01)
    return time.perf_counter()-t,peak/1024,p.returncode
O='/home/claude/obscura-dl/obscura'
B='http://127.0.0.1:8765/'
cases={
 'obscura':lambda u:[O,'--allow-private-network','fetch',B+u,'--dump','html'],
 'chrome':lambda u:['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--user-data-dir=/tmp/cprof','--dump-dom',B+u],
}
N=int(sys.argv[1]);out={}
for page in ['static.html','js.html']:
    for name,f in cases.items():
        run(f(page))
        r=[run(f(page)) for _ in range(N)]
        ts=[x[0]*1000 for x in r];ms=[x[1] for x in r]
        out[f'{name}:{page}']={'ms_med':round(statistics.median(ts)),'ms_min':round(min(ts)),'ms_max':round(max(ts)),'pss_mb_med':round(statistics.median(ms),1),'pss_mb_max':round(max(ms),1),'rc':sorted(set(x[2] for x in r))}
print(json.dumps(out,indent=1))
