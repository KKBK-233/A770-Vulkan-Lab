"""离线核验仓库中可复制的投稿及复现实验数据，遇到不一致即中止。"""
from analyze import ROOT,read,parse,check,summarize
from verify_stage32 import verify as verify_stage32
from pathlib import Path
import csv,hashlib,json,re,math
def verify_files():
    files=(ROOT/'SHA256SUMS').read_text().splitlines()
    for line in files:
        h,rel=line.split('  ',1)
        assert hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()==h,rel
    print('SHA256 OK',len(files))
def verify_submission():
    data=check(ROOT/'benchmarks/official.json')
    item=read('reports/intel-arc-a770-windows-llama.json')
    assert item['profile']['blocks']==35
    assert len(item['bench']['tests'])==6
    for t,r in zip(item['bench']['tests'],data):
        assert all(t[key]==r[key] for key in ('avg_ts','stddev_ts','n_depth','n_prompt','n_gen'))
    form=(ROOT/'SUBMISSION.md').read_text(encoding='utf8')
    assert len(form)<65000
    assert json.loads(form.split('~~~json\n')[1].split('~~~')[0])==data
    assert form.split('~~~text\n')[1].split('~~~')[0].strip()==(ROOT/'profiles/official-d0.log').read_text().strip()
    p=read('reports/phases.json')
    for tag in ['official','repeat','b13633']:
        for d in (0,4096):
            name=f'{tag}-d{d}'
            blocks=parse(ROOT/'profiles'/(name+'.log'),d)
            for phase in ('pp512','decode'):
                assert summarize(blocks,phase)==p[name][phase]
    print('Submission and timing blocks OK')
def verify_measurements():
    for path in sorted((ROOT/'benchmarks').glob('*.run.json')):
        assert json.loads(path.read_bytes())['code']==0
        check(path.with_name(path.name.replace('.run.json','.json')))
    for path in sorted((ROOT/'reports').glob('fa-*.csv')):
        rows=list(csv.DictReader(path.open()))
        assert rows
        for row in rows:
            assert row['val_errors']=='0' and row['validation']=='on'
            if row['status']=='PASS':
                assert row['non_finite']=='0' and row['verified']=='1'
                assert float(row['max_abs_err'])<=.002 and float(row['rmse'])<=.0005
                assert 0<float(row['min_us'])<=float(row['median_us'])<=float(row['max_us'])
    print('Benchmarks and kernel checks OK')
def verify_lab():
    lab=ROOT/'lab'
    if not (lab/'compare.csv').exists():return
    for mode in [0,1]:
        cases=(lab/f'test-{mode}.txt').read_text()
        events=(lab/f'test-{mode}.log').read_text()
        assert '14/14 tests passed' in cases and 'VK_LAYER_KHRONOS_validation' in events
        hits=re.findall(r'A770_LAB_STAGE16 rows=512 kv=(\d+)',events)
        assert sorted(map(int,hits))==(sorted([*range(2048,6145,512),4608]) if mode else [])
        assert len(parse(lab/f'profile-{mode}.log',4096))==43
    data=[read('lab/bench-%d-%d.json'%(i,m)) for i,m in enumerate([0,1,1,0],1)]
    stats=list(csv.DictReader((lab/'compare.csv').open()))
    assert len(stats)==6 and all(len(d)==6 for d in data)
    for row,records in zip(stats,zip(*data)):
        for record in records:
            assert record['build_commit']=='e251ff1fd-lab' and record['flash_attn']==1
            assert record['n_depth']==int(row['context']) and len(record['samples_ns'])==3
            ts=sum((record['n_prompt']+record['n_gen'])*1e9/t for t in record['samples_ns'])/3
            assert abs(ts-record['avg_ts'])<1e-5
        a,b,c,d=[r['avg_ts'] for r in records]
        assert abs((a+d)/2-float(row['avg_baseline']))<.00051
        assert abs((b+c)/2-float(row['avg_candidate']))<.00051
        assert abs(((b+c)/(a+d)-1)*100-float(row['change_pct']))<.0051
    control=read('lab/noflash.json')
    assert len(control)==6
    for r in control:
        assert r['flash_attn']==0 and len(r['samples_ns'])==5
        ts=sum((r['n_prompt']+r['n_gen'])*1e9/v for v in r['samples_ns'])/5
        assert abs(ts-r['avg_ts'])<1e-5
    for mode in ('self','stage','off'):
        log=(lab/f'quality-{mode}.txt').read_text(encoding='utf8')
        assert 'Same top p:' in log and 'Mean    KLD:' in log
    print('Lab checks OK')
def verify_links():
    for doc in ROOT.glob('*.md'):
        for target in re.findall(r'\]\(([^)]+)\)',doc.read_text(encoding='utf8')):
            if not target.startswith(('https://','#')):
                assert (ROOT/target.split('#')[0]).exists(),target
    print('Local links OK')
if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("请使用普通模式运行 Python 校验，去掉 -O 选项")
    verify_files()
    verify_submission()
    verify_measurements()
    verify_lab()
    verify_stage32()
    verify_links()
