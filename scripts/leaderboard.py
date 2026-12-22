"""生成基于锁定上游版本的排行榜差异，并在另一个干净目录验证应用结果。"""
import json,shutil,subprocess
from pathlib import Path
from analyze import ROOT,read,check
rev=(ROOT/'metadata/vk-evolve-rev.txt').read_text().strip()
src=ROOT/'work'/('vk-evolve-'+rev)
vk=src/'target/debug/vk-evolve.exe'
rel=Path('results/leaderboard')
check(ROOT/'benchmarks/official.json')
patch=ROOT/'reports/a770-leaderboard.patch'
name='intel-arc-a770-windows-llama.json'
out=ROOT/'reports'/name
def run(*args,cwd=ROOT,**kw):
    return subprocess.run(args,check=True,cwd=cwd,**kw)
run(vk,'leaderboard','validate','--check-readme',cwd=src)
run(vk,'bench','--from-json','benchmarks/official.json','--perf-log','profiles/official-d0.log','--os','windows','--arch','x86_64','--driver','Intel Arc 32.0.101.9034','--gpu-name','Intel Arc A770','--export',out)
data=read(out)
assert data['profile']['blocks']==35 and len(data['bench']['tests'])==6
for test,row in zip(data['bench']['tests'],read('benchmarks/official.json')):
    assert all(test[k]==row[k] for k in ['avg_ts','stddev_ts','n_prompt','n_gen','n_depth'])
# 与 B580 相同的导入格式，明确驱动能力和本次后端实际路径
note='ReBAR enabled. The driver exposes KHR cooperative matrices, but stock b13269 reports `matrix cores: none`. The profile includes warmup. In a separate d=4096 trace, `FLASH_ATTN_EXT` took 471.25 of 658.75 ms (71.5%) in the measured 512-token prompt block.'
d={}
for k,v in data.items():
    if k=='bench':d['hardware_note']=note
    d[k]=v
out.write_bytes((json.dumps(d,indent=2,ensure_ascii=False)+'\n').encode())
import tempfile
with tempfile.TemporaryDirectory(dir=ROOT/'work') as t:
    stage=Path(t)
    shutil.copytree(src/rel,stage/rel)
    def git(*args,**kw):
        return run('git','-c','core.autocrlf=false',*args,cwd=stage,**kw)
    git('init','-q')
    git('add','results')
    shutil.copy2(out,stage/rel/name)
    git('add','-N',str(rel/name))
    run(vk,'leaderboard','render',cwd=stage)
    git('diff','--check')
    patch.write_bytes(git('diff','--binary',stdout=subprocess.PIPE).stdout)
    # 在另一份原始快照中复验，无需真正提交到上游
    clean=stage/'clean'
    shutil.copytree(src/rel,clean/rel)
    run('git','init','-q',cwd=clean)
    run('git','-c','core.autocrlf=false','apply','--check',patch,cwd=clean)
    run('git','-c','core.autocrlf=false','apply',patch,cwd=clean)
    assert (clean/rel/name).read_bytes()==out.read_bytes()
    run(vk,'leaderboard','validate','--check-readme',cwd=clean)
    print('Validated',rev,patch.stat().st_size)

