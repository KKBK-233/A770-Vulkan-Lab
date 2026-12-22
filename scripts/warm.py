"""增加预热，消除初筛短任务中首轮偏慢对结论的影响。"""
from sweep import BASE,series
winner=(128,8,16,8,0,0,1,8)
# 覆盖阈值前、阈值处、真实 4K 新输入，以及 4K+2K 最长的一个块
tests=[]
for kv in [512,1536,2048,4608,6144]:
    for seed in (73,74):
        for config in ((BASE,winner) if seed==73 else (winner,BASE)):
            tests.append((config,(512,kv,16,seed,31,75 if kv<2048 else 21)))
series('warm',tests)
