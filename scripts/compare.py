"""并列保留两个轮次，避免只报告最好的轮次或百分比。"""
from analyze import check, ROOT
from statistics import mean,stdev
import csv
(ROOT/'reports').mkdir(exist_ok=True)
rows=[check(ROOT/'benchmarks'/f'paired-{i}-fa{fa}.json') for i,fa in enumerate((1,0,0,1),1)]
with (ROOT/'reports/paired.csv').open('w',encoding='utf8',newline='') as f:
    writer=csv.writer(f)
    writer.writerow(['context','task','on1','off2','off3','on4','on_mean','on_sd','off_mean','off_sd','off_vs_on_pct','delta_pair1_pct','delta_pair2_pct'])
    for group in zip(*rows):
        a,b,c,d=group
        ts=[r['avg_ts'] for r in group]
        def pool(pair):
            return [(r['n_prompt']+r['n_gen'])*1e9/ns for r in pair for ns in r['samples_ns']]
        on,off=pool((a,d)),pool((b,c))
        name=('PP'+str(a['n_prompt'])) if a['n_prompt'] else ('TG'+str(a['n_gen']))
        values=[*ts,mean(on),stdev(on),mean(off),stdev(off),100*(mean(off)/mean(on)-1),100*(ts[1]/ts[0]-1),100*(ts[2]/ts[3]-1)]
        row=[a['n_depth'],name,*[round(x,3) for x in values]]
        writer.writerow(row)
        print(*row)
