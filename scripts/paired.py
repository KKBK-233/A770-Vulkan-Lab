"""复测同一程序的开关差值。仅第一个官方标准测试作为投稿数据。"""
from run import ROOT,run,verify
import time
verify()
exe=ROOT/'runtimes/b13269/llama-bench.exe'
# 顺序平衡，限制并发，避免过度偏向刚启动或最后测试的组
for i,fa in enumerate((1,0,0,1),1):
    time.sleep(4)
    run(exe,f'paired-{i}-fa{fa}',f'-fa {fa} -p 512,2048 -n 128 -d 0,4096 -r 5 --delay 1')
