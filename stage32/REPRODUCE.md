# Reproduce the 32-column A770 test

Run `python scripts/verify.py` in the archive root to recompute the existing measurements without a model, Vulkan or network access. The following steps are for new runs. Use separate working copies and new output filenames.

## Inputs

| Input | SHA-256 |
| --- | --- |
| [Qwen2.5-3B-Instruct Q4_K_M](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct-GGUF/blob/7dabda4d13d513e3e842b20f0d435c732f172cbe/qwen2.5-3b-instruct-q4_k_m.gguf) | `626b4a6678b86442240e33df819e00132d3ba7dddfe1cdc4fbb18e0a9615c62d` |
| [Qwen3-0.6B Q8_0](https://huggingface.co/Qwen/Qwen3-0.6B-GGUF/blob/23749fefcc72300e3a2ad315e1317431b06b590a/Qwen3-0.6B-Q8_0.gguf) | `9465e63a22add5354d9bb4b99e90117043c7124007664907259bd16d043bb031` |
| [WikiText-2](https://huggingface.co/datasets/ggml-org/ci/resolve/main/wikitext-2-raw-v1.zip), extracted `wiki.test.raw` | `173c87a53759e0201f33e0ccf978e510c2042d7f2cb78229d9a50d79b9e7dd08` |
| Mixed Chinese, English and code generated with [make_input.py](make_input.py) | `1e3f2b540eff8b324aba85ace5b3eea796179d23c9228cf91428d71b2510c824` |

The models have 16 query heads with 2 and 8 K/V heads respectively. Both use 128-wide heads and FP16 K/V caches. The weight quantization differs from the cache format.

## Build stock and candidate

Start from two clean checkouts of [llama.cpp cc69a1f76](https://github.com/ggml-org/llama.cpp/commit/cc69a1f76b9990880a6cd7e06e0390260d1f74ab). Only in the candidate checkout, set `$archive` to the absolute path of the A770-Vulkan-Lab directory and apply the mail patch. Check each command succeeds before continuing.

```powershell
$patch = Join-Path $archive 'stage32/llama-flash-attn-a770.patch'
git apply --check $patch
git am $patch
```

Use a VS 2022 x64 developer shell with Vulkan SDK headers 1.4.370, Ninja and CMake. The compiler was MSVC 19.42. Both release builds use the standard ternary operator rules to preserve array references. The local build labels identify the tested snapshots. The source revision and diff above identify the code.

```powershell
$env:CL = '/utf-8 /Zc:ternary'
cmake -S . -B build -G Ninja -DCMAKE_BUILD_TYPE=Release -DGGML_VULKAN=ON -DGGML_NATIVE=ON -DGGML_BACKEND_DL=OFF -DGGML_CCACHE=OFF -DGGML_RPC=OFF -DLLAMA_BUILD_SERVER=OFF -DLLAMA_BUILD_APP=OFF -DLLAMA_BUILD_EXAMPLES=OFF -DLLAMA_BUILD_TESTS=ON -DLLAMA_BUILD_TOOLS=ON -DLLAMA_OPENSSL=OFF -DLLAMA_BUILD_UI=OFF
cmake --build build --target llama-bench llama-perplexity test-backend-ops -j 5
```

Our build labels were set with `-DLLAMA_BUILD_NUMBER=13671` and `-DLLAMA_BUILD_COMMIT=cc69a1f76-stock` or `-DLLAMA_BUILD_COMMIT=cc69a1f76-candidate`. The local binary fingerprints in [binaries.csv](binaries.csv) allow comparisons across these original runs. A new build can have different hashes.

## Isolate the Vulkan DLL

For the [same-executable run](same-exe.json), use block size 2048 and microbatch size 512. Start with identical complete binary directories. Our shared launcher was built with the test-grid sources described below, using the label `cc69a1f76-testbin`. The two release Vulkan DLLs were built separately on the pinned source. Replace **only** `ggml-vulkan.dll` in each of the two copies with the appropriate release DLL. Compare file hashes before measuring. Both copies print the same build label because it comes from the shared launcher.

Run the following command from the copied binary directories in stock, candidate, candidate, stock order, one process at a time. Use the absolute model path for Qwen2.5 3B Q4_K_M. Finally run it once with the stock DLL and `-fa 0`. For the [reverse-order repeat](same-exe-baab.json), run stock with FA off first, then enable FA and run candidate, stock, stock, candidate. Use no profiling, validation or diagnostic overrides.

```powershell
.\llama-bench.exe -m $model -fa 1 -p 2048 -n 0 -d 4096 -b 2048 -ub 512 -r 5 --delay 1 -o json
```

The archive lists the SHA-256 digest of every DLL and executable in both measured directories. The `vulkan` field in each process record identifies the DLL. The `result` field holds the original JSON row with the model path reduced to its filename.

## Measure throughput in separate release builds

Use the same model file for both checkouts. Start with a clean shell without `GGML_*`, `LLAMA_*`, Vulkan layer or diagnostic overrides. Use native Windows Vulkan. Check the device name and backend log. A was stock, B was the candidate. Set `$model` to the absolute file path. Each line is a separate command to be run in the matching build's source directory.

```powershell
.\build\bin\llama-bench.exe -m $model -fa 1 -p 512,2048 -n 128 -d 0,4096 -b 2048 -ub 512 -r 3 --delay 1 -o json
.\build\bin\llama-bench.exe -m $model -fa 0 -p 512,2048 -n 128 -d 0,4096 -b 2048 -ub 512 -r 3 --delay 1 -o json
.\build\bin\llama-bench.exe -m $model -fa 1 -p 2048 -n 0 -d 4096 -b 2048 -ub 512 -r 5 --delay 1 -o json
.\build\bin\llama-bench.exe -m $model -fa 1 -p 8192 -n 0 -d 0 -b 2048 -ub 512 -r 3 --delay 1 -o json
.\build\bin\llama-bench.exe -m $model -fa 1 -p 512 -n 0 -d 1024,1536,1792,2048 -b 2048 -ub 512 -r 3 --delay 1 -o json
```

1. Run the first command in ABBA order, followed by the second command on stock only. Do this for each model.
2. Run the third command in BAAB order with Qwen2.5 only. This is the independent confirmation.
3. Run each of the last two commands in ABBA order for each model. They cover long inputs and the transition around K/V length 2048.

The Qwen2.5 inputs give 16 query heads and two K/V heads. A depth-4096 pp512 invocation reaches K/V length 4608. A depth-4096 pp2048 invocation processes four 512-row chunks.

## Inspect the GPU profile separately

Use a separate PowerShell session for the following two commands. Repeat in ABBA order with Qwen2.5 only, reversing the depth order for the last two passes. Give each invocation its own stderr log and stdout JSON file.

```powershell
$env:GGML_VK_PERF_LOGGER = '1'
.\build\bin\llama-bench.exe -m $model -fa 1 -p 512 -n 32 -d 0 -b 2048 -ub 512 -r 1 --delay 1 -o json -v
.\build\bin\llama-bench.exe -m $model -fa 1 -p 512 -n 32 -d 4096 -b 2048 -ub 512 -r 1 --delay 1 -o json -v
```

End the profiling session before running throughput tests. The backend checks for the presence of `GGML_VK_PERF_LOGGER`, so setting its value to zero can leave it enabled.

## Check the stock and patched backends

On this host `Vulkan0` was the A770. Use a fresh shell with the SDK validation layer installed. If needed, set `VK_LAYER_PATH` to the SDK directory containing the layer manifest. Confirm that the loader actually inserts the validation layer.

```powershell
$env:VK_INSTANCE_LAYERS = 'VK_LAYER_KHRONOS_validation'
$env:VK_LOADER_DEBUG = 'layer'
.\build\bin\test-backend-ops.exe test -b Vulkan0 -o FLASH_ATTN_EXT -p '.*'
```

Inspect each build's supported shapes in another shell with no validation overrides.

```powershell
.\build\bin\test-backend-ops.exe support -b Vulkan0 -o FLASH_ATTN_EXT --output csv
```

## Isolate operator timing

Use a third clean copy of the pinned source. Apply **only** [test-grid.patch](test-grid.patch) there. This separate test fixture includes the 4608 shape, so applying both patches to the same test source would duplicate coverage. Build `test-backend-ops` with the same options. Copy the test binary and its dependencies into two new directories. Place the stock Vulkan DLL in one directory and the candidate Vulkan DLL in the other. Keep all other binaries identical. The original test executable is labeled `testbin` in the binary manifest.

Run the 53 directed CPU checks in both directories with validation enabled.

```powershell
$cases = 'hsk=128,hsv=128,nh=(2,nr23=\[8,1\]|8,nr23=\[2,1\]),kv=[0-9]+,nb=512,|hsk=128,hsv=128,nh=2,nr23=\[8,1\],kv=4608,nb=(1|64|128|256|384|511|513|1024),'
.\test-backend-ops.exe test -b Vulkan0 -o FLASH_ATTN_EXT -p $cases
```

Run the 38-shape operator grid without validation or logging. The [paired grid](guard-grid.csv) reports the internal iteration counts and microseconds per call.

```powershell
$shape = 'hsk=128,hsv=128,nh=(2,nr23=\[8,1\]|8,nr23=\[2,1\]),kv=[0-9]+,nb=[0-9]+,mask=[01],sinks=0,max_bias=0.000000,logit_softcap=0.000000,prec=f32,type_K=f16,type_V=f16,permute=\[0,2,1,3\]'
.\test-backend-ops.exe perf -b Vulkan0 -o FLASH_ATTN_EXT -p $shape
```

For [the full repeated grid](balanced-grid.csv), run that same command eight times in ABBA then BAAB order, one fresh process at a time. Each row records the mean microseconds per operation and internal iteration count for one shape in one process. For each shape, average the four process means per library with equal weights. Latency saved is 100 × (1 − candidate mean / stock mean).

To [exercise the 25 controls on their own](control-only.csv), repeat ABBA then BAAB with the narrower filter below. All staging-eligible shapes are absent from these processes.

```powershell
$controls = 'hsk=128,hsv=128,nh=(2,nr23=\[8,1\]|8,nr23=\[2,1\]),kv=([0-9]+,nb=512,mask=0|(512|1024|1536|1792),nb=512,mask=1|4608,nb=(64|128|256|384|1024),mask=1),sinks=0,max_bias=0.000000,logit_softcap=0.000000,prec=f32,type_K=f16,type_V=f16,permute=\[0,2,1,3\]'
.\test-backend-ops.exe perf -b Vulkan0 -o FLASH_ATTN_EXT -p $controls
```

For [the two shorter repeats](operator-repeats.csv), use the following nine-shape filter in ABBA order twice.

```powershell
$subset = 'hsk=128,hsv=128,(nh=2,nr23=\[8,1\],kv=(1536|2048|4608|8192|16384),nb=512,mask=1|nh=8,nr23=\[2,1\],kv=(2048|4608|8192),nb=512,mask=1|nh=2,nr23=\[8,1\],kv=4608,nb=512,mask=0),sinks=0,max_bias=0.000000,logit_softcap=0.000000,prec=f32,type_K=f16,type_V=f16,permute=\[0,2,1,3\]'
.\test-backend-ops.exe perf -b Vulkan0 -o FLASH_ATTN_EXT -p $subset
```

## Compare saved distributions

Use clean shells, FA on and no profiling or validation. Run the WikiText command on both models, once per build. Use a new `$outFile` for each run. Compare candidate and stock SHA-256 values for identical inputs.

```powershell
.\build\bin\llama-perplexity.exe -m $model -f wiki.test.raw -c 4096 -b 2048 -ub 512 -ngl all -fa on --chunks 4 --kl-divergence-base $outFile
Get-FileHash -Algorithm SHA256 -LiteralPath $outFile
```

For the mixed-text check, use [make_input.py](make_input.py) in an empty directory to generate `probe.txt`. Run Qwen2.5 once per build with `-f probe.txt -c 4608 --chunks 1` in place of the WikiText input, window size and chunk count. Keep all other options unchanged. These files are large, about 10.6 GiB for all six together. [distributions.csv](distributions.csv) records the hashes and scored positions.
