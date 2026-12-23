# Intel Arc A770 16 GB · Windows Vulkan 实测与算子验证台

> **English Summary** — Reproducible bare-metal `ggml-vulkan` (`llama.cpp`) profiling, counterbalanced A/B throughput harness, and scalar Flash Attention tiling study on **Intel Arc A770 16 GB** (Xe-HPG / Alchemist, Windows 10, driver `32.0.101.9034`, Vulkan `1.4.356`, ReBAR enabled):
> - **Stock Leaderboard Baseline (`b13269` / `467be7e23`, `Qwen2.5-3B-Instruct-Q4_K_M`, `-fa 1`):** `pp512` **2376.15 ± 21.81** (`d=0`) → **807.40 ± 9.54 tok/s** (`d=4096`); `pp2048` **1783.33 ± 6.30** → **708.97 ± 3.64 tok/s**; `tg128` **96.62 ± 0.50** → **78.48 ± 0.36 tok/s** ([`SUBMISSION.md`](SUBMISSION.md), [`reports/intel-arc-a770-windows-llama.json`](reports/intel-arc-a770-windows-llama.json), [`reports/a770-leaderboard.patch`](reports/a770-leaderboard.patch)).
> - **Root-Cause Attribution & `-fa 0` Control (`GGML_VK_PERF_LOGGER=1`, isolated from throughput runs):** Stock `llama.cpp` disables cooperative matrices on Windows Xe1 discrete GPUs (`matrix cores: none`), routing A770 through scalar `FLASH_ATTN_EXT`. At `d=4096`, `FLASH_ATTN_EXT` consumes **71.5%** (`471.25 / 658.75 ms`) of the `pp512` block (up from `10.6%` at `d=0`) and **30.0%** of decode time; simply disabling Flash Attention (`-fa 0`) lifts `d=4096` `pp2048` by **+95.5%** (`717.4 → 1402.4 tok/s`) and `tg128` by **+17.8%** (`78.67 → 92.69 tok/s`) ([`EXPERIMENTS.md`](EXPERIMENTS.md)).
> - **Scalar Flash Attention Tiling Study (`b13633`, counterbalanced ABBA runs, when `-fa 1` is kept enabled):** Narrowing `block_cols` from `32` to `16` with shared-memory K/V staging (`128-8-32-8-0-0-0-8` → `128-8-16-8-0-0-1-8` for `HSK=HSV=128`, `FP16` KV, `n_rows=512`, `2048 <= KV <= 6144`) improves `d=4096` prefill under `-fa 1` by **+45.93%** (`pp512`) and **+51.84%** (`pp2048`: `696.93` → `1058.21 tok/s`), while decode (`tg128`: `81.16` → `81.45 tok/s`) is unchanged and disabling FA (`1404.43 tok/s`) remains faster on this 3B/4K setup. Passes **14/14** backend reference tests and **74** standalone `Khronos` validation-layer + CPU numeric parity runs (`max_abs_err <= 4.67e-4`) ([`LAB.md`](LAB.md), [`REPRODUCE.md`](REPRODUCE.md)).
> - **Offline Integrity Check:** Run `python scripts/verify.py` (Python 3.11+ stdlib only) to verify all 115 file SHA-256 digests, recompute nanosecond sample statistics, and cross-check per-block GPU dispatch logs.

---

**可投稿，尚未向上游发布。** [查看英文投稿内容](SUBMISSION.md) · [上游表单](https://github.com/AccursedGalaxy/vk-evolve/issues/new?template=benchmark-submission.yml) · [标准原始 JSON](benchmarks/official.json) · [排行榜补丁](reports/a770-leaderboard.patch)

**另有一组实用结果**　[交替开关复测](EXPERIMENTS.md)中，4K 上下文下关闭 Flash Attention，输入 2048 的速度提高 95.5%，生成速度提高 17.8%。合成样本的首选 token 一致率为 99.045%。

**实验算子**　[保留 Flash Attention 的分块实验](LAB.md)在同一台机器上将 4K 历史、2048 输入从 696.93 提至 1058.21 token/s。后端定向用例两组各 14/14 通过。仅供研究。

## 手机投稿

1. 打开[英文稿](SUBMISSION.md)，复制标题。打开[项目的投稿表单](https://github.com/AccursedGalaxy/vk-evolve/issues/new?template=benchmark-submission.yml)，系统选 Windows，驱动填 `Intel Arc 32.0.101.9034`。
2. 复制英文稿第一个代码块到 JSON 栏。第二个代码块是可选的 GPU 日志。把 Notes 填入备注即可。
3. 用表单提交一次即可。若选择代码贡献路线，[补丁](reports/a770-leaderboard.patch)已在 [vk-evolve 452c2375](https://github.com/AccursedGalaxy/vk-evolve/tree/452c2375315110e3be5a0e06f5fe71c7da1a561e) 上独立应用并通过 `leaderboard validate --check-readme`，包括原有四项及新增一项。无需同时发两次。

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
