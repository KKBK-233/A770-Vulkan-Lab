"""复核原始基准和每个调度块，区分预热、填充历史、实测输入和生成。"""
import collections,csv,json,math,re,statistics
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SIG='MUL_MAT_VEC q4_K m=11008 n=1 k=2048'
def read(name):
    return json.loads((ROOT/name).read_bytes())
def check(file):
    data=json.loads(file.read_bytes())
    assert len(data)==6
    keys=[(d,p,g) for d in (0,4096) for p,g in ((512,0),(2048,0),(0,128))]
    assert [(r['n_depth'],r['n_prompt'],r['n_gen']) for r in data]==keys
    for r in data:
        assert r['backends']=='Vulkan' and 'A770' in r['gpu_info']
        assert r['model_size']==2098976768 and r['model_n_params']==3397103616
        assert r['n_batch']==2048 and r['n_ubatch']==512 and r['type_k']==r['type_v']=='f16'
        assert r['build_commit']=={13269:'467be7e23',13633:'e251ff1fd'}[r['build_number']]
        assert r['flash_attn']==int('no-fa' not in file.stem and 'fa0' not in file.stem)
        times=r['samples_ns']
        assert len(times)==len(r['samples_ts'])==(5 if 'paired' in file.name else 3)
        rate=[(r['n_prompt']+r['n_gen'])*1e9/n for n in times]
        assert math.isclose(statistics.mean(rate),r['avg_ts'],abs_tol=1e-5)
        assert math.isclose(statistics.stdev(rate),r['stddev_ts'],abs_tol=1e-5)
        assert all(math.isclose(x,y,rel_tol=5.1e-6) for x,y in zip(rate,r['samples_ts']))
    return data

def parse(file,depth):
    chunks=file.read_text(encoding='utf8').split('Vulkan Timings:')[1:]
    assert len(chunks)==35+depth//512,(file,len(chunks))
    blocks=[]
    for i,chunk in enumerate(chunks):
        total=float(re.search(r'Total time: ([\d.eE+-]+) us',chunk)[1])
        ops=re.findall(r'^(.+?): (\d+) x [\d.e+-]+ us = ([\d.e+-]+) us',chunk,re.M)
        n,kv=map(int,re.search(r'q\(128,(\d+),16,1\),\s+k\(128,(\d+),2,1\)',chunk).groups())
        names={name:(int(count),float(us)) for name,count,us in ops}
        assert len(names)==len(ops) and total>0
        assert math.isclose(sum(x[1] for x in names.values()),total,rel_tol=2e-5),(file,i,total,sum(x[1] for x in names.values()))
        if i==0: phase='warmup-pp'
        elif i<=depth//512: phase='context'
        elif i==1+depth//512: phase='pp512'
        elif i==2+depth//512: phase='warmup-tg'
        else: phase='decode'
        if phase=='decode':
            assert n==1 and kv==depth+256 and names[SIG][0]==72
        if phase=='pp512': assert n==512 and kv==depth+512
        blocks.append((phase,n,kv,total,names))
    assert sum(b[0]=='decode' for b in blocks)==32
    return blocks

def summarize(blocks,phase):
    subset=[b for b in blocks if b[0]==phase]
    total=sum(b[3] for b in subset)
    times=collections.Counter()
    calls=collections.Counter()
    for *_,ops in subset:
        for name,(count,us) in ops.items():
            if name.startswith('FLASH_ATTN_EXT '):name='FLASH_ATTN_EXT'
            times[name]+=us
            calls[name]+=count
    return dict(blocks=len(subset),total_ms=total/1000,median_ms=statistics.median(b[3] for b in subset)/1000,
        ops=[dict(name=k,dispatches=calls[k],ms=v/1000,share=100*v/total) for k,v in times.most_common()])

if __name__=='__main__':
    reports=ROOT/'reports'
    reports.mkdir(exist_ok=True)
    summary={}
    with (reports/'blocks.csv').open('w',encoding='utf8',newline='') as f:
        w=csv.writer(f)
        w.writerow(['run','block','phase','query_rows','kv_padded','gpu_us','fa_us','q4k_11008_vec_us'])
        for name in ('official','repeat','b13633'):
            for depth in (0,4096):
                label=f'{name}-d{depth}'
                blocks=parse(ROOT/'profiles'/(label+'.log'),depth)
                for i,(phase,n,kv,total,ops) in enumerate(blocks,1):
                    fa=sum(us for k,(_,us) in ops.items() if k.startswith('FLASH_ATTN_EXT '))
                    w.writerow([label,i,phase,n,kv,total,fa,ops.get(SIG,(0,0))[1]])
                summary[label]={k:summarize(blocks,k) for k in ['pp512','decode']}
                for phase,d in summary[label].items():
                    print(label,phase,round(d['total_ms'],2),round(d['median_ms'],2),[(r['name'][:22],round(r['share'],2)) for r in d['ops'] if r['name'] in ('FLASH_ATTN_EXT',SIG)])
    (reports/'phases.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf8')
    for file in sorted((ROOT/'benchmarks').glob('*.json')):
        if '.run.' not in file.name and file.with_suffix('.run.json').exists():
            rows=check(file)
            print(file.stem,*[round(r['avg_ts'],2) for r in rows])

