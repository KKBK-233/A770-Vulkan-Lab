"""保持其他选项不变，对比两个官方构建的非融合注意力路径。"""
from run import ROOT,run,verify
verify()
for build in ('b13269','b13633'):
    run(ROOT/'runtimes'/build/'llama-bench.exe',build+'-no-fa','-fa 0 -p 512,2048 -n 128 -d 0,4096 -r 3 --delay 1')
