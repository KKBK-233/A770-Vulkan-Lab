"""按 vk-evolve 的标准参数测量，原始标准输出和诊断日志分开保留。"""
import argparse,datetime,hashlib,json,os,subprocess,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
MODEL='qwen2.5-3b-instruct-q4_k_m.gguf'
SHA='626b4a6678b86442240e33df819e00132d3ba7dddfe1cdc4fbb18e0a9615c62d'
def verify():
    with (ROOT/'models'/MODEL).open('rb') as f:
        if hashlib.file_digest(f,'sha256').hexdigest()!=SHA:
            raise ValueError('模型校验失败')

def run(exe,name,params,trace=False,env_add=None):
    # 单进程执行，日志环境变量仅传给单独的剖析进程
    out=ROOT/('profiles' if trace else 'benchmarks')
    out.mkdir(exist_ok=True)
    log=out/(name+'.log')
    raw=out/(name+'.json')
    record=out/(name+'.run.json')
    if any(p.exists() for p in [log,raw,record]):
        raise FileExistsError(name)
    env={k:v for k,v in os.environ.items() if not k.startswith(('GGML_','LLAMA_','A770_LAB_'))}
    extra=dict(env_add or {})
    if trace: extra['GGML_VK_PERF_LOGGER']='1'
    env.update(extra)
    args=['-m',MODEL]+params.split()+['-o','json']
    print(name,*args,flush=True)
    t=time.monotonic()
    meta={'start':datetime.datetime.now().astimezone().isoformat(),'exe':str(exe),'args':args,'env':extra}
    with raw.open('xb') as stdout,log.open('xb') as stderr:
        p=subprocess.run([str(exe),*args],cwd=ROOT/'models',env=env,stdout=stdout,stderr=stderr,timeout=900)
    meta.update(elapsed_s=round(time.monotonic()-t,3),code=p.returncode)
    record.write_text(json.dumps(meta,indent=2),encoding='utf8')
    p.check_returncode()
    data=json.loads(raw.read_bytes())
    for r in data:
        if 'A770' not in r['gpu_info'] or r['model_size']!=2098976768 or r['avg_ts']<=0:
            raise ValueError('设备、模型或结果异常')
        print(r['n_depth'],r['n_prompt'],r['n_gen'],round(r['avg_ts'],2),round(r['stddev_ts'],2),flush=True)
    return data

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--name',default='official')
    parser.add_argument('--exe',type=Path,default=ROOT/'runtimes/b13269/llama-bench.exe')
    parser.add_argument('--subset',choices=['bench','profile','all'],default='all')
    a=parser.parse_args()
    verify()
    if a.subset!='profile':
        run(a.exe.resolve(),a.name,'-fa 1 -p 512,2048 -n 128 -d 0,4096 -r 3 --delay 1')
    if a.subset!='bench':
        run(a.exe.resolve(),a.name+'-d0','-fa 1 -p 512 -n 32 -r 1 --delay 1',True)
        run(a.exe.resolve(),a.name+'-d4096','-fa 1 -p 512 -n 32 -d 4096 -r 1 --delay 1',True)

