# 对照实验

[返回首页](README.md) · [每轮结果](reports/paired.csv) · [分析脚本](scripts/compare.py)

## Flash Attention 开关

固定 Windows 原生 Vulkan、b13269、Qwen2.5-3B-Instruct Q4_K_M、FP16 KV，按[开](benchmarks/paired-1-fa1.json)、[关](benchmarks/paired-2-fa0.json)、[关](benchmarks/paired-3-fa0.json)、[开](benchmarks/paired-4-fa1.json)运行。每轮每项 5 次，轮次间至少 4 秒，计时器关闭。表中每格汇总两个独立进程的 10 个样本，由原始纳秒计算算术平均吞吐及样本标准差。

| 历史 / 任务 | 开启，token/s | 关闭，token/s | 关闭后变化 |
|---|---:|---:|---:|
| 0 / 输入 512 | 2363.3 ± 9.5 | 2395.1 ± 7.9 | +1.3% |
| 0 / 输入 2048 | 1786.9 ± 13.8 | 2146.0 ± 6.5 | +20.1% |
| 0 / 生成 128 | 96.82 ± 0.32 | 106.61 ± 0.38 | +10.1% |
| 4K / 输入 512 | 808.0 ± 14.9 | 1528.2 ± 18.9 | +89.1% |
| 4K / 输入 2048 | 717.4 ± 8.7 | 1402.4 ± 1.7 | +95.5% |
| 4K / 生成 128 | 78.67 ± 0.36 | 92.69 ± 3.43 | +17.8% |

4K 输入 2048 的两组前后配对分别提高 95.4% 和 95.6%。[另一官方构建 b13633 开启](benchmarks/b13633.json)与[关闭](benchmarks/b13633-no-fa.json)时，同一项为 683.47 和 1394.65 token/s。后者是单轮每项 3 次，部分生成样本波动较大。没有锁频，也没有记录温度和功耗。测试仅覆盖这张显卡和 3B 模型。更大模型、不同 KV 类型或更长上下文可能有不同的显存要求和表现。

![4K 的 9 个连续调度块](reports/context.svg)

图中前八块填充上下文，第九块处理新的 512 个输入 token。它们同属一份启用计时器的日志，不能当成九轮独立测速。第二份 [4K 复测](profiles/repeat-d4096.log) 里，第九块的 Flash Attention 占比为 70.4%。

## 输出差异

[生成固定合成语料并运行检查](scripts/quality.py)，使用 b13269 的 llama-perplexity 和单个 4608 token 窗口。把开启 Flash Attention 的分布保存作比较基准。开启时自比的首选 token 一致率为 100%，关闭后为 99.045%，平均 KL 散度 0.000481，最大 0.080312。工具报告的困惑度从 1.409752 变为 1.407136。

这是重复性较高的合成语料，不能据此判断实际回答质量。自比中差值接近零，工具输出部分差值的不确定度为 NaN，未用这些字段推断显著性。加载时三次均有相同的词表控制符警告。保留[基准](reports/quality-base.log)、[自比](reports/quality-self.log)、[开关对比](reports/quality-off.log)全文。

## 复测顺序

在独立副本中运行，若已有同名数据，请改用新的输出目录以免覆盖。先完成 README 中的模型与程序准备。无需访问网络即可重算前两项。

~~~powershell
python scripts/analyze.py
python scripts/compare.py
python scripts/chart.py
python scripts/paired.py
python scripts/quality.py
~~~

吞吐差值取关闭除以开启再减一。标准投稿仍为项目规定的开启状态，独立对照不混入排行榜。
