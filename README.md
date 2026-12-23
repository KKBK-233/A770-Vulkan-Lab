# Intel Arc A770 16 GB · Windows Vulkan 实测与算子验证

[vk-evolve #65 · report and patch](https://github.com/AccursedGalaxy/vk-evolve/pull/65) · [32-column candidate and data](stage32/README.md) · [Mail patch](stage32/llama-flash-attn-a770.patch) · [Reproduce the A/B test](stage32/REPRODUCE.md) · [Merged stock benchmark](https://github.com/AccursedGalaxy/vk-evolve/pull/64)

On an Intel Arc A770 with Windows driver 32.0.101.9034, staging K/V in workgroup memory sped up masked scalar Flash Attention. With 4,096 cached tokens and 2,048 new tokens on Qwen2.5-3B Q4_K_M, the [same-executable test](stage32/same-exe.json) measured **694.86 → 929.24 tokens/s (+33.7%)** with FA enabled. Only the Vulkan library changed. In the [reverse order](stage32/same-exe-baab.json) throughput rose from 686.30 to 930.03 tokens/s (+35.5%). The candidate keeps the 32-column tile. Generation remained close to stock. Turning FA off still gave faster prefill on both tested models.

The [stock profile](reports/blocks.csv) was submitted with [vk-evolve #64](https://github.com/AccursedGalaxy/vk-evolve/pull/64). In a separate depth-4096 run, Flash Attention accounted for 471.25 of 658.75 ms in the 512-token prompt block. The [new profiles](stage32/blocks.csv) compare two builds on the same newer source revision. Keep the two datasets separate.

## 三组实验的区别

| 版本 | 用途 | 可核对的结果 |
| --- | --- | --- |
| b13269，官方 Windows Vulkan | [排行榜基线](SUBMISSION.md) | 已合入 [vk-evolve #64](https://github.com/AccursedGalaxy/vk-evolve/commit/fa64bbaeb14b7694d8f533b18117284989b1b9c0)，只含原版成绩 |
| b13633，早期试验 | [16 列与 K/V 暂存](LAB.md) | 4K 历史下 pp2048 提升 51.84%，同时修改两个参数，保留为实验记录 |
| cc69a1f76，当前候选 | [保留 32 列，只在指定形状暂存 K/V](stage32/README.md) | [只替换 Vulkan 库](stage32/same-exe.json)提升 33.7%，[反序复测](stage32/same-exe-baab.json)提升 35.5%，[逐块日志](stage32/profiles/)和[纳秒样本](stage32/bench.json)可离线复核 |

已将实验报告和可用 `git am` 应用的候选补丁提交至 [vk-evolve #65](https://github.com/AccursedGalaxy/vk-evolve/pull/65)。[原版基线 #64](https://github.com/AccursedGalaxy/vk-evolve/pull/64) 已合入排行榜。两个 PR 都在 vk-evolve 仓库，llama.cpp 主线需要单独评审。

**最新候选**在 Windows A770 的部分带掩码预填充场景启用，未改着色器或生成调度。新版本 4K 历史下再输入 512 个 token，整个实测块的 GPU 时间由 688.37 ms 降至 502.61 ms，其中 Flash Attention 由 496.84 ms 降至 312.26 ms。只有一张 16 GB 显卡和一个驱动版本的实测。

**使用建议**见[交替开关复测](EXPERIMENTS.md)。在这台电脑上，关闭 FA 仍有更高的提示词处理速度。本文将 FA 开启时的调度收益与关闭 FA 的对照分开列出。性能日志也和标准吞吐测试分开采集。

在仓库根目录运行 `python scripts/verify.py` 可离线核对 SHA-256 清单、逐次计时和阶段统计。使用 Python 3.11 或更新版本，无需模型和 GPU。下表仅列已提交的 b13269 官方版成绩。

## 排行榜标准成绩

单位为 token/s，均值 ± 样本标准差。每项 3 次，采用首轮标准测量，未按峰值挑选。

| 工作负载 | 空上下文 | 已有 4096 token |
|---|---:|---:|
| 输入 512 | 2376.15 ± 21.81 | 807.40 ± 9.54 |
| 输入 2048 | 1783.33 ± 6.30 | 708.97 ± 3.64 |
| 生成 128 | 96.62 ± 0.50 | 78.48 ± 0.36 |

[原始吞吐数据](benchmarks/official.json) · [硬件诊断](reports/doctor.json) · [排行榜数据](reports/intel-arc-a770-windows-llama.json) · [独立复测](benchmarks/repeat.json)

同一台 Windows 10 19045、i5-10400F、Arc A770、驱动 32.0.101.9034、原生 Vulkan 1.4.356，ReBAR 开启，系统电源计划为高性能。驱动支持协作矩阵，两个官方版本都显示 `matrix cores: none`。[b13269 对 Xe1 独显的限制](https://github.com/ggml-org/llama.cpp/blob/b13269/ggml/src/ggml-vulkan/ggml-vulkan.cpp#L18804)。未修改驱动或绕过检查。

## 长上下文的主要耗时

| GPU 日志统计 | 空上下文 | 已有 4096 token |
|---|---:|---:|
| 输入 512 的计时块 | 210.19 ms | 658.75 ms |
| 其中 Flash Attention | 22.37 ms / 10.6% | 471.25 ms / 71.5% |
| 生成 32 个 token 的总时间 | 364.67 ms | 429.04 ms |
| 生成时 Flash Attention 占比 | 17.9% | 30.0% |
| 生成时 Q4_K 11008 × 2048 矩阵向量乘占比 | 27.3% | 23.4% |

[空上下文日志](profiles/official-d0.log) · [4K 日志](profiles/official-d4096.log) · [全部调度块](reports/blocks.csv) · [分阶段算子统计](reports/phases.json)

空上下文日志共 35 块，取第 2 块作输入，第 4 至 35 块作生成。4K 日志共 43 块，排除预热和 8 个填充块，取第 10 块作输入，第 12 至 43 块作生成。每阶段用算子总耗时除以相应调度块总耗时。日志中的 K 长度包含填充。性能计时器会降低吞吐，标准成绩来自单独关闭计时器的测试。

![4K 上下文逐块耗时](reports/context.svg)

## 复现

[离线验证、下载和复测步骤](REPRODUCE.md)

从 [b13269 官方发布](https://github.com/ggml-org/llama.cpp/releases/tag/b13269) 解压 Windows Vulkan x64 到 `runtimes/b13269/`。将[指定模型](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct-GGUF/resolve/7dabda4d13d513e3e842b20f0d435c732f172cbe/qwen2.5-3b-instruct-q4_k_m.gguf) 放入 `models/`。使用 Python 3.11 以上版本。

~~~powershell
python scripts/run.py --name my-run
python scripts/analyze.py
~~~

第一条另存本机数据，防止覆盖原始成绩。第二条重新解析本库保存的官方版、复测和新版日志，交叉核对耗时与吞吐。原始测速 JSON 未改动，日志已去掉本机路径。仓库不含模型或可执行程序。
