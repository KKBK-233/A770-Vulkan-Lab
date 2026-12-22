"""在同一实验构建上做 CPU 对照、数值检查、模型计时，结果与官方版分开放置。"""
import os,subprocess,re,sys,json,time
from pathlib import Path
from run import ROOT,MODEL,verify
bin_dir=ROOT/'work/b/bin'
dst=ROOT/'lab'
dst.mkdir(exist_ok=True)
def invoke(label,tool,args,stage=False,trace=False,validation=False,perf=False):
    # 实验变量仅作用于子进程。显式排除外部环境遗留的参数。
    env={k:v for k,v in os.environ.items() if not k.startswith(('A770_LAB_','GGML_','LLAMA_'))}
    if stage:env['A770_LAB_STAGE16']='1'
    if trace:env['A770_LAB_TRACE']='1'
    if validation:
        env['VK_LAYER_PATH']=str((ROOT/'runtimes/sdk/Bin') if (ROOT/'runtimes/sdk/Bin').exists() else Path(os.environ['VULKAN_SDK'])/'Bin')
        env['VK_INSTANCE_LAYERS']='VK_LAYER_KHRONOS_validation'
        env['VK_LOADER_DEBUG']='layer'
    if perf:env['GGML_VK_PERF_LOGGER']='1'
    if perf or (trace and tool=='llama-perplexity'):args.append('-v')
    print(label,*args,flush=True)
    p=subprocess.run([str(bin_dir/(tool+'.exe')),*args],cwd=ROOT/'models',env=env,capture_output=True,timeout=600)
    (dst/(label+'.log')).write_bytes(p.stderr)
    (dst/(label+('.json' if tool=='llama-bench' else '.txt'))).write_bytes(p.stdout)
    if p.returncode:print((p.stdout+p.stderr)[-1400:].decode(errors='replace'),flush=True)
    p.check_returncode()
    log=(p.stdout+p.stderr).decode('utf8',errors='replace')
    assert not re.search('Validation Error|VUID-|DEVICE_LOST|VK_ERROR_',log,re.I),label
    if validation:assert 'VK_LAYER_KHRONOS_validation' in log
    if trace:
        hits=sorted({int(x) for x in re.findall(r'A770_LAB_STAGE16 rows=512 kv=(\d+)',log)})
        print('KVs',hits,flush=True)
        assert hits and all(2048<=i<=6144 and i%512==0 for i in hits)
    if tool=='llama-bench':
        records=json.loads(p.stdout)
        for r in records:
            assert r['backends']=='Vulkan' and r['gpu_info'].find('A770')>=0 and r['model_size']==2098976768
            print(r['build_commit'],r['n_depth'],r['n_prompt'],r['n_gen'],round(r['avg_ts'],2),flush=True)
    return log

def backend():
    # 后端原生测试用例比较 CPU 和 Vulkan。额外打开 Vulkan 验证层。
    params=r'hsk=128,hsv=128,nh=2,nr23=\[8,1\],kv=[0-9]+,nb=512,'
    args=['test','-b','Vulkan0','-o','FLASH_ATTN_EXT','-p',params]
    for active in (False,True):
        log=invoke('test-'+str(int(active)),'test-backend-ops',args,active,active,True)
        print([s[:110] for s in log.splitlines() if 'tests passed' in s or 'backend' in s and 'passed' in s][-3:])
        assert log.count('hsk=128,hsv=128,nh=2,')>=12
def bench():
    # 只改影响输入阶段的参数。使用对称顺序，分别记录吞吐和计时器输出。
    for i,active in enumerate([False,True,True,False],1):
        time.sleep(3)
        args=['-m',MODEL,'-fa','1','-p','512,2048','-n','128','-d','0,4096','-r','3','--delay','1','-o','json']
        invoke(f'bench-{i}-{int(active)}','llama-bench',args,active)
    for active in (False,True):
        args=['-m',MODEL,'-fa','1','-p','512','-n','32','-d','4096','-r','1','--delay','1','-o','json']
        invoke('profile-'+str(int(active)),'llama-bench',args,active,active,False,True)
def quality(replay=False):
    # 与相同编译版本的未改路径比对相同输入上的概率分布
    assert (ROOT/'work/probe.txt').exists()
    for label,stage in [('base',False),('self',False),('stage',True)]:
        if replay and label!='stage':continue
        args=['-m',MODEL,'-f','../work/probe.txt','-c','4608','-b','2048','-ub','512','-ngl','all','-fa','on','--chunks','1','--kl-divergence-base','../work/lab.kld']
        if label!='base':args.append('--kl-divergence')
        log=invoke('quality-'+label,'llama-perplexity',args,stage,stage)
        if label!='base':
            assert 'Mean    KLD:' in log and 'Same top p:' in log
            for line in log.splitlines():
                if 'Mean    KLD:' in line or 'Same top p:' in line:print(line.encode('ascii','replace').decode())
def reference():
    # 同一二进制的关闭 FA 参考组，单独运行，不拼进对称顺序的两组数据
    args=['-m',MODEL,'-fa','0','-p','512,2048','-n','128','-d','0,4096','-r','5','--delay','1','-o','json']
    invoke('noflash','llama-bench',args)
    assert (ROOT/'work/lab.kld').exists()
    args=['-m',MODEL,'-f','../work/probe.txt','-c','4608','-b','2048','-ub','512','-ngl','all','-fa','off','--chunks','1','--kl-divergence-base','../work/lab.kld','--kl-divergence']
    log=invoke('quality-off','llama-perplexity',args)
    assert 'Mean    KLD:' in log and 'Same top p:' in log
if __name__=='__main__':
    verify()
    for key in sys.argv[1:]:{'reference':reference,'backend':backend,'bench':bench,'quality':quality,'replay':lambda:quality(True)}[key]()
