"""相同输入上的分布对照，只作计算路径检查，不能据此评价模型质量。"""
from run import ROOT,MODEL,verify
import subprocess,os
verify()
work=ROOT/'work'
work.mkdir(exist_ok=True)
# 使用可再生的合成样本，无本机文档或用户对话
text=[]
for i in range(400):
    a,b,c=(i*13+97)%157,(i*7+11)%89,(i*113+17)%301
    if i%3==0:text.append(f'记录 {i}。早班装入 {a} 个零件，午班补入 {b} 个，次日需要 {c} 个。差额为 {a+b-c}。')
    elif i%3==1:text.append(f'On day {i} the reading moved from {a} to {b}. The reference value was {c}. The absolute change in the reading was {abs(a-b)} units.')
    else:text.append(f'def batch_{i}(x):\n    return (x * {a} + {b}) % {c+1}\n')
(work/'probe.txt').write_bytes(('\n'.join(text)+'\n').encode('utf8'))
exe=ROOT/'runtimes/b13269/llama-perplexity.exe'
env={k:v for k,v in os.environ.items() if not k.startswith(('LLAMA_','GGML_','A770_LAB_'))}
for label,fa,compare in [('base','on',False),('self','on',True),('off','off',True)]:
    args=[str(exe),'-m','../models/'+MODEL,'-f','probe.txt','-c','4608','-b','2048','-ub','512','-ngl','all','-fa',fa,'--chunks','1','--kl-divergence-base','reference.kld']
    if compare:args.append('--kl-divergence')
    log=work/('quality-'+label+'.log')
    print(label,flush=True)
    with log.open('wb') as f:
        p=subprocess.run(args,stdout=f,stderr=subprocess.STDOUT,env=env,cwd=work,timeout=300)
    s=log.read_text(encoding='utf8',errors='replace')
    print(s[-700:],flush=True)
    p.check_returncode()
    if compare:assert 'Same top p:' in s and 'Mean    KLD:' in s
    else:assert (work/'reference.kld').stat().st_size>100000000

