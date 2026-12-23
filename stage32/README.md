# Masked scalar Flash Attention on an Arc A770

With Flash Attention enabled, Qwen2.5-3B prompt throughput on a Windows Arc A770 rose from **694.86 to 929.24 tokens/s (+33.7%)** with 4,096 cached tokens and 2,048 new tokens. [This comparison](same-exe.json) keeps the executable and all other libraries identical. Only the Vulkan DLL changes. A [reverse-order repeat](same-exe-baab.json) gave +35.5%. The [candidate patch](llama-flash-attn-a770.patch) stages K/V in workgroup memory and keeps the original 32-column tile. Generation stayed close to stock. With these two models and cache settings, turning Flash Attention off still gave faster prefill.

The report and patch were submitted in [vk-evolve #65](https://github.com/AccursedGalaxy/vk-evolve/pull/65) as a follow-up to [vk-evolve #64](https://github.com/AccursedGalaxy/vk-evolve/pull/64). The leaderboard uses stock b13269. The [earlier 16-column experiment](../LAB.md) uses b13633. Every stock vs. candidate comparison below uses [llama.cpp cc69a1f76](https://github.com/ggml-org/llama.cpp/commit/cc69a1f76b9990880a6cd7e06e0390260d1f74ab). These newer results are separate from the official leaderboard.

## Platform and scope

One Arc A770 16 GB, PCI `8086:56A0`, Windows 10 build 19045, Intel driver 32.0.101.9034, Vulkan 1.4.356, ReBAR on, 48 KiB of workgroup memory, Core i5-10400F. Measured on 2026-12-23 UTC without a clock lock. All repeats used this same PC. Other driver releases and the 8 GB model are unverified.

[llama.cpp disables cooperative matrices on Windows Xe1 discrete GPUs](https://github.com/ggml-org/llama.cpp/blob/cc69a1f76b9990880a6cd7e06e0390260d1f74ab/ggml/src/ggml-vulkan/ggml-vulkan.cpp#L21227-L21231). This machine reports `matrix cores: none`. The candidate keeps that policy. It selects shared-memory staging after the backend knows that the optimized mask is active. It changes no shader, flag or decode path.

The dispatch requires the Intel Windows proprietary driver, device 0x56A0, scalar FA, FP16 support, FP16 K/V, FP32 accumulation, an aligned input, 128-wide heads, exactly 512 query rows and a backend K/V dimension of 2048–16384. The kernel may see a padded K/V dimension. Row lists and dequantized K/V paths are excluded. The existing shared-memory limit check must pass. A device ID alone does not distinguish memory capacity. The dispatcher does not restrict head counts. The measured models both have 16 query heads, with two or eight K/V heads.

## Throughput with 4,096 cached tokens

### Changing only the Vulkan DLL

The strictest comparison uses the exact same `llama-bench.exe`, benchmark implementation and supporting libraries for both builds. [All 25 timing samples and binary hashes](same-exe.json) are recorded together. Each of the first four processes ran five samples of pp2048 with depth 4096 and FA enabled. The last process used the stock library with FA disabled. The clock was unlocked. These figures are specific to Qwen2.5 3B Q4_K_M.

| Process | 1 · stock | 2 · candidate | 3 · candidate | 4 · stock | 5 · stock, FA off |
| --- | ---: | ---: | ---: | ---: | ---: |
| Mean tokens/s | 692.66 | 929.20 | 929.29 | 697.07 | 1407.82 |

The mean over ten FA-on samples per library was **694.86 → 929.24 tokens/s**. Pairing the first two processes gives +34.1% and pairing the last two FA-on processes in reverse order gives +33.3%. The FA-off comparison contains five samples from a single process.

The [reverse-order session](same-exe-baab.json) began with a new FA-off measurement, followed by the same task in BAAB order. No binaries changed between sessions. The FA-on average over ten samples per library was **686.30 → 930.03 tokens/s (+35.5%)**. The first and second adjacent pairs gave +34.4% and +36.6%.

| Process | 1 · stock, FA off | 2 · candidate | 3 · stock | 4 · stock | 5 · candidate |
| --- | ---: | ---: | ---: | ---: | ---: |
| Mean tokens/s | 1403.13 | 929.35 | 691.48 | 681.12 | 930.71 |

### Separate release builds

All entries are tokens/s. A is stock with FA enabled and B is the patched build with FA enabled. Each ABBA row averages six timed samples per build across two processes. The FA-off column is a separate stock process with three samples. The independent BAAB repeat isolates one task with five samples per process.

| Model | Task | Order | A | B | B vs. A | FA off |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| Qwen2.5 3B Q4_K_M | pp512 | ABBA | 764.59 | 1018.46 | +33.2% | 1493.53 |
| Qwen2.5 3B Q4_K_M | pp2048 | ABBA | 603.93 | 905.44 | +49.9% | 1385.04 |
| Qwen2.5 3B Q4_K_M | pp2048 | BAAB | 625.43 | 906.37 | +44.9% | — |
| Qwen2.5 3B Q4_K_M | tg128 | ABBA | 80.47 | 80.31 | −0.2% | 88.63 |
| Qwen3 0.6B Q8_0 | pp512 | ABBA | 650.75 | 1363.15 | +109.5% | 2742.22 |
| Qwen3 0.6B Q8_0 | pp2048 | ABBA | 545.89 | 1180.80 | +116.3% | 2461.31 |
| Qwen3 0.6B Q8_0 | tg128 | ABBA | 170.79 | 170.49 | −0.2% | 141.15 |

The initial Qwen2.5 pp2048 stock process means were 584.34 and 623.52. The BAAB run checks sensitivity to that spread. The stock rate was higher in the same-executable run. These experiments were conducted at different times. Their spread cannot be attributed to build labels or any single variable across schedules. With no cached tokens, pp2048 improved by 4.8% on Qwen2.5 and 4.2% on Qwen3.

[The 30 separate-build process outputs](bench.json) preserve the original results and command arguments with model paths shortened to filenames. [Throughput samples](throughput.csv) and [independent repeats](confirmation.csv) retain all 320 durations, including transition tests and pp8192. Each rate is the number of input or generated tokens divided by the corresponding sample duration. The profiler was off throughout these measurements.

## Where the time went

[Eight separate profiler runs](profiles/) for Qwen2.5 contain [312 timing blocks](blocks.csv). Per depth the order is ABBA. Each pair of process totals is averaged. Units are milliseconds of GPU time. “FA” sums all `FLASH_ATTN_EXT` operations in that phase.

| Depth | Phase | Stock total | Candidate total | Stock FA | Candidate FA |
| ---: | --- | ---: | ---: | ---: | ---: |
| 0 | 512 prompt tokens | 214.96 | 213.37 | 24.57 | 24.11 |
| 4096 | 512 prompt tokens | 688.37 | 502.61 | 496.84 | 312.26 |
| 0 | 32 generated tokens | 345.13 | 345.61 | 59.71 | 59.84 |
| 4096 | 32 generated tokens | 418.08 | 418.84 | 124.60 | 124.79 |

At depth 4096, the measured prompt block saved **185.76 ms**, including **184.58 ms in FA**. On stock, the single `MUL_MAT_VEC q4_K m=11008 n=1 k=2048` shape accounted for 30.0% of decode time at depth 0 and 25.3% at depth 4096. FA went from 17.3% to 29.8% of decode time. Those shares use summed operation times divided by summed block times.

Each log contains every Vulkan timing block. Non-timing output was removed. Count blocks from one. Use block 2 at depth 0 or block 10 at depth 4096 for the prompt. Skip prompt warmup, context fill and the first decode warmup. Use the final 32 blocks for generation. The [original leaderboard breakdown](../reports/blocks.csv) uses an older binary and a separate set of runs.

## Operator checks

The [38-shape comparison](guard-grid.csv) uses identical test executables and changes only the Vulkan DLL. The 13 shapes expected to select staging all took less time in that pass. The median reduction was 34.65%. The other 25 ranged from a 5.55% gain to a 19.10% slowdown in a single pass. Timing on unchanged paths can vary.

In the [full ABBA then BAAB sweep](balanced-grid.csv) each shape ran in four processes per library. Each process received equal weight regardless of its internal iteration count. For each shape, percentage saved is 100 × (1 − mean candidate time / mean stock time). All 13 eligible shapes took less time on average. The median reduction across shapes was **28.90%** (range 3.11% to 56.44%). Twelve were faster in all four adjacent stock/candidate pairs.

The exception was the eight-K/V-head case at length 2048. It saved 6.22% in ABBA, lost 0.20% in BAAB and saved 3.11% overall. This puts the lower bound in question. At length 4608 the two-head and eight-head cases saved 28.90% and 54.72%, respectively. All of these comparisons used 512 query rows with the mask enabled.

The 25 controls in the full sweep had a median saving of 0.49%, ranging from a 3.33% slowdown to an 11.97% speedup. With two K/V heads at length 4608, the 64- and 1024-row controls went from 19.10% and 12.42% slower in the first pass to 11.97% and 1.81% faster in the full sweep. Neither row count selects the new branch.

A separate [control-only sweep](control-only.csv) used the same ABBA then BAAB order without any eligible shapes. Median latency increased by 0.15% across these 25 shapes (range 2.92% slower to 2.42% faster). The 64- and 1024-row controls were 1.76% and 1.49% slower. At 384 rows, every adjacent pair was slower in this sweep (2.92% on average), while the same shape was 2.30% faster in the full sweep. These changes do not establish an effect of staging on the control paths.

The [two independent repeats on the same host](operator-repeats.csv) use nine of those shapes in ABBA order. All have 512 query rows. Positive values mean lower latency.

| K/V heads | K/V length | Mask | Repeat 1 | Repeat 2 |
| ---: | ---: | --- | ---: | ---: |
| 2 | 1536 | yes, control | +0.02% | −1.91% |
| 2 | 4608 | no, control | −1.73% | −0.37% |
| 2 | 4608 | yes | +33.46% | +36.04% |
| 8 | 2048 | yes | +5.55% | +6.25% |
| 8 | 4608 | yes | +56.20% | +56.45% |

A second A770 or driver is particularly useful at the 2048 boundary with eight K/V heads. The [diagnostic comparison of tile size and staging](https://github.com/KKBK-233/vk-evolve/blob/e67d9ac7484aed170224d9c8b3341914244c4b8e/results/llama-flash-attn-a770.md#why-keep-32-columns) explains why we kept 32 columns. Its diagnostic switches are absent from both release builds.

## Correctness

Against the CPU reference, stock passed 6,420 supported `FLASH_ATTN_EXT` cases and the candidate passed 6,421. Both ran with the Khronos validation layer enabled and zero Vulkan validation errors. A second full candidate run reproduced all 6,435 per-case statuses, including the unsupported cases. The same 14 unsupported cases are excluded from both pass counts. [Per-case results](validation.csv) match the corresponding support inventories. The added case uses 512 query rows, 4608 K/V entries and an attention mask. A separate set of 53 directed checks passed on each release Vulkan library.

[Three pairs of saved distributions](distributions.csv) matched byte for byte across 18,679 scored positions. These files use 16-bit encoded log probabilities. This does not establish bitwise equality of raw floating-point logits. The archive contains sizes and SHA-256 digests. The large distribution files are local only.

[Build and rerun instructions](REPRODUCE.md) include the input hashes, additional tests and exact commands. From the repository root, `python scripts/verify.py` verifies the archive offline and recomputes the timing tables using Python 3.11+.

Codex assisted with implementation, measurement scripts and reporting. All reported timings and backend checks ran on the physical A770 described above.
