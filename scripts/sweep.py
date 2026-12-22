"""使用 vk-evolve 原始测试台，对相同标量着色器做有限的参数对照。"""
import csv,os,subprocess,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
# 元组依次为工作组、每块行数、列数、行拆分、显式子组、Q 寄存器缓存、共享暂存、D 拆分
BASE=(128,8,32,8,0,0,0,8)
def variants():
    yield BASE
    for wg,br,bc,rs,sg in [
          (128,8,32,8,0),(128,8,16,8,0),(128,4,32,4,0),(64,4,32,4,0),
          (64,8,32,8,0),(128,8,32,4,0),(128,8,32,4,32),(64,8,32,4,16),
          (64,4,32,4,16),(64,8,32,8,8),(64,8,16,8,8),(128,8,16,8,16),
          (128,8,32,8,16),(128,16,32,8,0),(256,8,32,8,0),(64,4,16,4,0)]:
        for regs in (0,1):
            x=(wg,br,bc,rs,sg,regs,0,8)
            if x!=BASE:yield x
    for wg,br,bc,rs in [(128,8,32,8),(128,8,16,8),(64,8,32,8),(128,4,32,4)]:
        yield wg,br,bc,rs,0,0,1,8
    for wg,br,bc,rs in [(128,8,32,8),(128,8,16,8),(64,8,32,8),(64,4,32,4)]:
        yield wg,br,bc,rs,0,0,0,4

def measure(cfg,n,kv,nh,seed,iters,warmup=5):
    wg,br,bc,rs,sg,regs,staging,ds=cfg
    # 避免跨行规约。显式子组承担一整行，其他配置使用共享内存规约。
    assert not sg or sg*rs==wg
    assert br%rs==0 and wg%(ds*rs)==0 and bc%(wg//ds//rs)==0
    env=dict(os.environ,VK_LAYER_PATH=str((ROOT/'runtimes/sdk/Bin') if (ROOT/'runtimes/sdk/Bin').exists() else Path(os.environ['VULKAN_SDK'])/'Bin'),OMP_NUM_THREADS='6')
    cache=ROOT/'work/refs'
    cache.mkdir(exist_ok=True)
    opts=dict(hsk=128,hsv=128,n=n,kv=kv,nh=nh,sg=sg,wg=wg,br=br,bc=bc,d_split=ds,row_split=rs,
        flags=regs*32,shmem_staging=staging,limit_shmem=0,seed=seed,warmup=warmup,iters=iters)
    args=['work/fa.exe','work/fa.spv','--require-validation','--ref-cache-dir','work/refs']
    for key,val in opts.items():args+=['--'+key.replace('_','-'),str(val)]
    p=subprocess.run(args,cwd=ROOT,env=env,capture_output=True,text=True,timeout=120)
    found=dict(re.findall(r'(\w+)=([^\s]+)',p.stdout))
    if 'Arc(TM) A770' not in p.stdout or found.get('validation')!='on' or found.get('verified')!='1' or found.get('val_errors')!='0' or 'VK_VALIDATION' in p.stderr:
        raise RuntimeError((p.stdout,p.stderr[:1100]))
    good=p.returncode==0 and found['status']=='PASS' and int(found['non_finite'])==0 and float(found['max_abs_err'])<=.002 and float(found['rmse'])<=.0005
    if good:assert 0<float(found['min_us'])<=float(found['median_us'])<=float(found['max_us'])
    return dict(tag='-'.join(map(str,cfg)),**opts,**{k:found[k] for k in ('status','validation','verified','val_errors','non_finite','max_abs_err','rmse','median_us','min_us','max_us','tflops')})
def series(label,tests):
    results=[]
    with (ROOT/'reports'/('fa-'+label+'.csv')).open('x',encoding='utf8',newline='') as f:
        for config,shape in tests:
            row=measure(config,*shape)
            if not results:
                w=csv.DictWriter(f,fieldnames=list(row))
                w.writeheader()
            w.writerow(row)
            f.flush()
            results.append(row)
            print(label,row['tag'],shape,row['status'],row['median_us'],flush=True)
    return results
if __name__=='__main__':
    # 初筛、扩大形状、独立随机种子复测。任何未通过 CPU 检查的候选均淘汰。
    (ROOT/'reports').mkdir(exist_ok=True)
    rows=series('screen',[(c,(128,2048,4,42,11)) for c in variants()])
    def best(data,k):
        return [tuple(map(int,r['tag'].split('-'))) for r in sorted(data,key=lambda x:float(x['median_us'])) if r['status']=='PASS' and float(r['median_us'])>0][:k]
    selected=list(dict.fromkeys([BASE]+best(rows,6)))
    large=series('large',[(c,(512,4608,16,43,15)) for c in selected])
    winner=best(large,1)[0]
    print('winner',winner,flush=True)
    series('confirm',[(c,(512,kv,16,seed,21)) for kv in (512,4608) for seed in (51,52) for c in ((BASE,winner) if seed==51 else (winner,BASE))])
