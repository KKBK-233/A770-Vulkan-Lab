"""复算实验版本分组吞吐和测量区间内的算子耗时，不与排行榜成绩混用。"""
import csv,json,statistics,math,re
from analyze import ROOT,parse,summarize
def summarize_lab():
    lab=ROOT/'lab'
    runs=[]
    for i,mode in enumerate((0,1,1,0),1):
        records=json.loads((lab/f'bench-{i}-{mode}.json').read_bytes())
        assert len(records)==6
        for row in records:
            assert row['build_commit']=='e251ff1fd-lab' and row['build_number']==13633 and row['flash_attn']==1
            assert 'A770' in row['gpu_info'] and row['model_size']==2098976768
            assert len(row['samples_ns'])==3
            assert math.isclose(statistics.mean((row['n_prompt']+row['n_gen'])*1e9/t for t in row['samples_ns']),row['avg_ts'],abs_tol=.00001)
        runs.append(records)
    results=[]
    for group in zip(*runs):
        a,b,c,d=group
        def rates(pair):return [(r['n_prompt']+r['n_gen'])*1e9/ns for r in pair for ns in r['samples_ns']]
        assert len(set((r['n_depth'],r['n_prompt'],r['n_gen']) for r in group))==1
        base,stage=rates([a,d]),rates([b,c])
        x,y=statistics.mean(base),statistics.mean(stage)
        results.append(dict(context=a['n_depth'],task='PP'+str(a['n_prompt']) if a['n_prompt'] else 'TG128',
            avg_baseline=round(x,3),sd_baseline=round(statistics.stdev(base),3),
            avg_candidate=round(y,3),sd_candidate=round(statistics.stdev(stage),3),
            change_pct=round(100*(y/x-1),2),pair1_pct=round(100*(b['avg_ts']/a['avg_ts']-1),2),
            pair2_pct=round(100*(c['avg_ts']/d['avg_ts']-1),2)))
    with (lab/'compare.csv').open('w',encoding='utf8',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(results[0]))
        writer.writeheader()
        writer.writerows(results)
    for mode in [0,1]:
        log=(lab/f'profile-{mode}.log')
        blocks=parse(log,4096)
        summary=summarize(blocks,'pp512')
        print('PP512',mode,summary['total_ms'],next(x for x in summary['ops'] if x['name']=='FLASH_ATTN_EXT'))
        assert '14/14 tests passed' in (lab/f'test-{mode}.txt').read_text()
    for label in ('self','stage'):
        text=(lab/f'quality-{label}.log').read_text(encoding='utf8')+(lab/f'quality-{label}.txt').read_text(encoding='utf8')
        print(label,[x for x in text.splitlines() if 'Same top p:' in x or 'Mean    KLD:' in x])
if __name__=='__main__':summarize_lab()
