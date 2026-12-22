"""把 4K 构建过程中连续的九个调度块画成堆叠条形图。"""
from analyze import ROOT
import csv
rows=[r for r in csv.DictReader((ROOT/'reports/blocks.csv').open()) if r['run']=='official-d4096' and r['phase'] in ('context','pp512')]
assert len(rows)==9
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 595" role="img" aria-labelledby="chart-title">',
   '<title id="chart-title">GPU time per 512-token block as the context grows</title>',
   '<rect width="720" height="595" rx="18" fill="#101e30"/>',
   '<g font-family="Segoe UI,Arial,sans-serif" fill="#eef6ff">']
def text(x,y,txt,size=19,fill='#eef6ff',weight=400):
    s.append(f'<text x="{x}" y="{y}" fill="{fill}" font-weight="{weight}" font-size="{size}">{txt}</text>')
def rect(x,y,w,h,fill):
    s.append(f'<rect x="{x}" y="{y}" width="{w:.2f}" height="{h}" fill="{fill}"/>')
text(28,37,'A770   /   512-token prompt blocks',27,weight=700)
text(28,69,'GPU milliseconds   ·   b13269   ·   Qwen2.5-3B Q4_K_M',18,'#afc4dc')
rect(29,88,16,16,'#91a9c3')
text(55,102,'Other ops',18)
rect(175,88,16,16,'#32d7bb')
text(201,102,'Flash Attention',18)
text(28,145,'Prior tokens',17,'#afc4dc')
text(604,145,'Total ms',17,'#afc4dc')
for i,r in enumerate(rows):
    y=159+41*i
    total=float(r['gpu_us'])/1000
    fa=float(r['fa_us'])/1000
    x=140+(total-fa)*.675
    text(32,y+19,str(i*512))
    rect(140,y,(total-fa)*.675,25,'#91a9c3')
    rect(x,y,fa*.675,25,'#32d7bb')
    text(610,y+19,f'{total:.1f}',19)
    if fa>110:text(x+10,y+19,f'{fa:.1f}',17,'#072a29',700)
text(28,551,'Blocks 1–8 fill the context. Block 9 is the measured prompt.',17,'#bccfe0')
text(28,576,'One d=4096 trace. Warmup excluded. GPU timings only.',17,'#bccfe0')
s+=['</g>','</svg>']
(ROOT/'reports/context.svg').write_bytes(('\n'.join(s)+'\n').encode())
