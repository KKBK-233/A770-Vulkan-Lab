# [bench] Intel Arc A770 16 GB (Windows 10 / 32.0.101.9034)

## Operating system

Windows

## Vulkan driver version

Intel Arc 32.0.101.9034

## llama-bench -o json

~~~json
[
  {
    "build_commit": "467be7e23",
    "build_number": 13269,
    "cpu_info": "Intel(R) Core(TM) i5-10400F CPU @ 2.90GHz",
    "gpu_info": "Intel(R) Arc(TM) A770 Graphics",
    "backends": "Vulkan",
    "model_filename": "qwen2.5-3b-instruct-q4_k_m.gguf",
    "model_type": "qwen2 3B Q4_K - Medium",
    "model_size": 2098976768,
    "model_n_params": 3397103616,
    "n_batch": 2048,
    "n_ubatch": 512,
    "n_threads": 6,
    "cpu_mask": "0x0",
    "cpu_strict": false,
    "poll": 50,
    "type_k": "f16",
    "type_v": "f16",
    "n_gpu_layers": -1,
    "n_cpu_moe": 0,
    "split_mode": "layer",
    "main_gpu": 0,
    "no_kv_offload": false,
    "flash_attn": 1,
    "devices": "auto",
    "tensor_split": "0.00",
    "tensor_buft_overrides": "none",
    "load_mode": "auto",
    "lazy_mode": "auto",
    "embeddings": false,
    "no_op_offload": 0,
    "no_host": false,
    "repack": true,
    "fit_target": 0,
    "fit_min_ctx": 0,
    "n_prompt": 512,
    "n_gen": 0,
    "n_depth": 0,
    "test_time": "2026-12-22T19:52:47Z",
    "avg_ns": 215487166,
    "stddev_ns": 1978709,
    "avg_ts": 2376.145088,
    "stddev_ts": 21.813134,
    "samples_ns": [ 213527000, 215450800, 217483700 ],
    "samples_ts": [ 2397.82, 2376.41, 2354.2 ]
  },
  {
    "build_commit": "467be7e23",
    "build_number": 13269,
    "cpu_info": "Intel(R) Core(TM) i5-10400F CPU @ 2.90GHz",
    "gpu_info": "Intel(R) Arc(TM) A770 Graphics",
    "backends": "Vulkan",
    "model_filename": "qwen2.5-3b-instruct-q4_k_m.gguf",
    "model_type": "qwen2 3B Q4_K - Medium",
    "model_size": 2098976768,
    "model_n_params": 3397103616,
    "n_batch": 2048,
    "n_ubatch": 512,
    "n_threads": 6,
    "cpu_mask": "0x0",
    "cpu_strict": false,
    "poll": 50,
    "type_k": "f16",
    "type_v": "f16",
    "n_gpu_layers": -1,
    "n_cpu_moe": 0,
    "split_mode": "layer",
    "main_gpu": 0,
    "no_kv_offload": false,
    "flash_attn": 1,
    "devices": "auto",
    "tensor_split": "0.00",
    "tensor_buft_overrides": "none",
    "load_mode": "auto",
    "lazy_mode": "auto",
    "embeddings": false,
    "no_op_offload": 0,
    "no_host": false,
    "repack": true,
    "fit_target": 0,
    "fit_min_ctx": 0,
    "n_prompt": 2048,
    "n_gen": 0,
    "n_depth": 0,
    "test_time": "2026-12-22T19:52:54Z",
    "avg_ns": 1148425133,
    "stddev_ns": 4063425,
    "avg_ts": 1783.326585,
    "stddev_ts": 6.302091,
    "samples_ns": [ 1147446700, 1152888300, 1144940400 ],
    "samples_ts": [ 1784.83, 1776.41, 1788.74 ]
  },
  {
    "build_commit": "467be7e23",
    "build_number": 13269,
    "cpu_info": "Intel(R) Core(TM) i5-10400F CPU @ 2.90GHz",
    "gpu_info": "Intel(R) Arc(TM) A770 Graphics",
    "backends": "Vulkan",
    "model_filename": "qwen2.5-3b-instruct-q4_k_m.gguf",
    "model_type": "qwen2 3B Q4_K - Medium",
    "model_size": 2098976768,
    "model_n_params": 3397103616,
    "n_batch": 2048,
    "n_ubatch": 512,
    "n_threads": 6,
    "cpu_mask": "0x0",
    "cpu_strict": false,
    "poll": 50,
    "type_k": "f16",
    "type_v": "f16",
    "n_gpu_layers": -1,
    "n_cpu_moe": 0,
    "split_mode": "layer",
    "main_gpu": 0,
    "no_kv_offload": false,
    "flash_attn": 1,
    "devices": "auto",
    "tensor_split": "0.00",
    "tensor_buft_overrides": "none",
    "load_mode": "auto",
    "lazy_mode": "auto",
    "embeddings": false,
    "no_op_offload": 0,
    "no_host": false,
    "repack": true,
    "fit_target": 0,
    "fit_min_ctx": 0,
    "n_prompt": 0,
    "n_gen": 128,
    "n_depth": 0,
    "test_time": "2026-12-22T19:52:59Z",
    "avg_ns": 1324779433,
    "stddev_ns": 6815889,
    "avg_ts": 96.621558,
    "stddev_ts": 0.495779,
    "samples_ns": [ 1321906800, 1319870200, 1332561300 ],
    "samples_ts": [ 96.8298, 96.9792, 96.0556 ]
  },
  {
    "build_commit": "467be7e23",
    "build_number": 13269,
    "cpu_info": "Intel(R) Core(TM) i5-10400F CPU @ 2.90GHz",
    "gpu_info": "Intel(R) Arc(TM) A770 Graphics",
    "backends": "Vulkan",
    "model_filename": "qwen2.5-3b-instruct-q4_k_m.gguf",
    "model_type": "qwen2 3B Q4_K - Medium",
    "model_size": 2098976768,
    "model_n_params": 3397103616,
    "n_batch": 2048,
    "n_ubatch": 512,
    "n_threads": 6,
    "cpu_mask": "0x0",
    "cpu_strict": false,
    "poll": 50,
    "type_k": "f16",
    "type_v": "f16",
    "n_gpu_layers": -1,
    "n_cpu_moe": 0,
    "split_mode": "layer",
    "main_gpu": 0,
    "no_kv_offload": false,
    "flash_attn": 1,
    "devices": "auto",
    "tensor_split": "0.00",
    "tensor_buft_overrides": "none",
    "load_mode": "auto",
    "lazy_mode": "auto",
    "embeddings": false,
    "no_op_offload": 0,
    "no_host": false,
    "repack": true,
    "fit_target": 0,
    "fit_min_ctx": 0,
    "n_prompt": 512,
    "n_gen": 0,
    "n_depth": 4096,
    "test_time": "2026-12-22T19:53:05Z",
    "avg_ns": 634189800,
    "stddev_ns": 7468729,
    "avg_ts": 807.404188,
    "stddev_ts": 9.540102,
    "samples_ns": [ 626111800, 635613200, 640844400 ],
    "samples_ts": [ 817.745, 805.521, 798.946 ]
  },
  {
    "build_commit": "467be7e23",
    "build_number": 13269,
    "cpu_info": "Intel(R) Core(TM) i5-10400F CPU @ 2.90GHz",
    "gpu_info": "Intel(R) Arc(TM) A770 Graphics",
    "backends": "Vulkan",
    "model_filename": "qwen2.5-3b-instruct-q4_k_m.gguf",
    "model_type": "qwen2 3B Q4_K - Medium",
    "model_size": 2098976768,
    "model_n_params": 3397103616,
    "n_batch": 2048,
    "n_ubatch": 512,
    "n_threads": 6,
    "cpu_mask": "0x0",
    "cpu_strict": false,
    "poll": 50,
    "type_k": "f16",
    "type_v": "f16",
    "n_gpu_layers": -1,
    "n_cpu_moe": 0,
    "split_mode": "layer",
    "main_gpu": 0,
    "no_kv_offload": false,
    "flash_attn": 1,
    "devices": "auto",
    "tensor_split": "0.00",
    "tensor_buft_overrides": "none",
    "load_mode": "auto",
    "lazy_mode": "auto",
    "embeddings": false,
    "no_op_offload": 0,
    "no_host": false,
    "repack": true,
    "fit_target": 0,
    "fit_min_ctx": 0,
    "n_prompt": 2048,
    "n_gen": 0,
    "n_depth": 4096,
    "test_time": "2026-12-22T19:53:12Z",
    "avg_ns": 2888753566,
    "stddev_ns": 14797168,
    "avg_ts": 708.968717,
    "stddev_ts": 3.640159,
    "samples_ns": [ 2893952300, 2872058800, 2900249600 ],
    "samples_ts": [ 707.683, 713.077, 706.146 ]
  },
  {
    "build_commit": "467be7e23",
    "build_number": 13269,
    "cpu_info": "Intel(R) Core(TM) i5-10400F CPU @ 2.90GHz",
    "gpu_info": "Intel(R) Arc(TM) A770 Graphics",
    "backends": "Vulkan",
    "model_filename": "qwen2.5-3b-instruct-q4_k_m.gguf",
    "model_type": "qwen2 3B Q4_K - Medium",
    "model_size": 2098976768,
    "model_n_params": 3397103616,
    "n_batch": 2048,
    "n_ubatch": 512,
    "n_threads": 6,
    "cpu_mask": "0x0",
    "cpu_strict": false,
    "poll": 50,
    "type_k": "f16",
    "type_v": "f16",
    "n_gpu_layers": -1,
    "n_cpu_moe": 0,
    "split_mode": "layer",
    "main_gpu": 0,
    "no_kv_offload": false,
    "flash_attn": 1,
    "devices": "auto",
    "tensor_split": "0.00",
    "tensor_buft_overrides": "none",
    "load_mode": "auto",
    "lazy_mode": "auto",
    "embeddings": false,
    "no_op_offload": 0,
    "no_host": false,
    "repack": true,
    "fit_target": 0,
    "fit_min_ctx": 0,
    "n_prompt": 0,
    "n_gen": 128,
    "n_depth": 4096,
    "test_time": "2026-12-22T19:53:23Z",
    "avg_ns": 1630923433,
    "stddev_ns": 7425748,
    "avg_ts": 78.484232,
    "stddev_ts": 0.358122,
    "samples_ns": [ 1633667000, 1636586900, 1622516400 ],
    "samples_ts": [ 78.3513, 78.2116, 78.8898 ]
  }
]
~~~

## Optional GGML_VK_PERF_LOGGER=1 log

~~~text
load_backend: loaded RPC backend from ggml-rpc.dll
ggml_vulkan: Found 1 Vulkan devices:
ggml_vulkan: 0 = Intel(R) Arc(TM) A770 Graphics (Intel Corporation) | uma: 0 | rebar: 1 | fp16: 1 | bf16: 0 | fp4: 0 | warp size: 32 | shared memory: 49152 | int dot: 1 | matrix cores: none
load_backend: loaded Vulkan backend from ggml-vulkan.dll
load_backend: loaded CPU backend from ggml-cpu-haswell.dll
----------------
Vulkan Timings:
ADD: 179 x 56.883 us = 10182.2 us
FLASH_ATTN_EXT dst(128,16,512,1),  q(128,512,16,1),  k(128,512,2,1),  v(128,512,2,1),  m(512,512,1,1): 36 x 650.222 us = 23408 us (3302.69 GFLOPS/s)
GET_ROWS: 2 x 4.114 us = 8.228 us
GLU: 36 x 283.399 us = 10202.4 us
MUL_MAT q4_K m=11008 n=512 k=2048: 70 x 1141.52 us = 79906.2 us (20218.5 GFLOPS/s)
MUL_MAT q4_K m=2048 n=512 k=11008: 18 x 1380.59 us = 24850.7 us (16720.6 GFLOPS/s)
MUL_MAT q4_K m=2048 n=512 k=2048: 72 x 8167.74 us = 588077 us (525.717 GFLOPS/s)
MUL_MAT q4_K m=256 n=512 k=2048: 54 x 144.779 us = 7818.1 us (3707.29 GFLOPS/s)
MUL_MAT q6_K m=2048 n=512 k=11008: 17 x 2354.28 us = 40022.9 us (9805.27 GFLOPS/s)
MUL_MAT q6_K m=256 n=512 k=2048: 18 x 173.338 us = 3120.09 us (3096.48 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=2048 n=1 k=11008: 1 x 61.406 us = 61.406 us (734.24 GFLOPS/s)
MUL_MAT_VEC q4_K m=11008 n=1 k=2048: 2 x 59.765 us = 119.53 us (754.25 GFLOPS/s)
MUL_MAT_VEC q6_K m=151936 n=1 k=2048: 1 x 981.25 us = 981.25 us (634.067 GFLOPS/s)
RMS_NORM_MUL RMS_NORM(2048,1,1,1): 2 x 12.525 us = 25.051 us
RMS_NORM_MUL RMS_NORM(2048,512,1,1): 71 x 21.198 us = 1505.08 us
ROPE: 36 x 30.844 us = 1110.4 us
ROPE_VIEW_SET_ROWS ROPE: 36 x 8.432 us = 303.579 us
SET_ROWS: 36 x 7.963 us = 286.703 us
Total time: 791989 us.
----------------
Vulkan Timings:
ADD: 179 x 20.147 us = 3606.48 us
FLASH_ATTN_EXT dst(128,16,512,1),  q(128,512,16,1),  k(128,512,2,1),  v(128,512,2,1),  m(512,512,1,1): 36 x 621.362 us = 22369 us (3456.09 GFLOPS/s)
GET_ROWS: 2 x 4.218 us = 8.437 us
GLU: 36 x 280.413 us = 10094.9 us
MUL_MAT q4_K m=11008 n=512 k=2048: 70 x 1132.47 us = 79272.8 us (20380.1 GFLOPS/s)
MUL_MAT q4_K m=2048 n=512 k=11008: 18 x 1371.2 us = 24681.6 us (16835.2 GFLOPS/s)
MUL_MAT q4_K m=2048 n=512 k=2048: 72 x 245.225 us = 17656.2 us (17510.1 GFLOPS/s)
MUL_MAT q4_K m=256 n=512 k=2048: 54 x 139.373 us = 7526.17 us (3851.09 GFLOPS/s)
MUL_MAT q6_K m=2048 n=512 k=11008: 17 x 2205.86 us = 37499.6 us (10465 GFLOPS/s)
MUL_MAT q6_K m=256 n=512 k=2048: 18 x 174.77 us = 3145.88 us (3071.11 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=2048 n=1 k=11008: 1 x 59.635 us = 59.635 us (756.045 GFLOPS/s)
MUL_MAT_VEC q4_K m=11008 n=1 k=2048: 2 x 59.609 us = 119.218 us (756.224 GFLOPS/s)
MUL_MAT_VEC q6_K m=151936 n=1 k=2048: 1 x 981.354 us = 981.354 us (633.999 GFLOPS/s)
RMS_NORM_MUL RMS_NORM(2048,1,1,1): 2 x 12.578 us = 25.156 us
RMS_NORM_MUL RMS_NORM(2048,512,1,1): 71 x 20.168 us = 1431.95 us
ROPE: 36 x 30.348 us = 1092.54 us
ROPE_VIEW_SET_ROWS ROPE: 36 x 9.42 us = 339.151 us
SET_ROWS: 36 x 7.796 us = 280.665 us
Total time: 210191 us.
----------------
Vulkan Timings:
ADD: 1 x 5.781 us = 5.781 us
FLASH_ATTN_EXT dst(128,16,1,1),  q(128,1,16,1),  k(128,256,2,1),  v(128,256,2,1),  m(256,1,1,1): 36 x 694.83 us = 25013.9 us (3.01822 GFLOPS/s)
GET_ROWS: 2 x 4.036 us = 8.072 us
GLU: 36 x 3.902 us = 140.503 us
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=11008: 18 x 52.904 us = 952.282 us (852.228 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 71 x 15.277 us = 1084.7 us (548.948 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=256 n=1 k=2048: 54 x 6.386 us = 344.863 us (164.15 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=2048 n=1 k=11008: 18 x 58.411 us = 1051.4 us (771.886 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=256 n=1 k=2048: 18 x 11.544 us = 207.802 us (90.8064 GFLOPS/s)
MUL_MAT_VEC q4_K m=11008 n=1 k=2048: 72 x 42.7 us = 3074.45 us (1055.67 GFLOPS/s)
MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 1 x 13.854 us = 13.854 us (605.353 GFLOPS/s)
MUL_MAT_VEC q6_K m=151936 n=1 k=2048: 1 x 1047.6 us = 1047.6 us (593.906 GFLOPS/s)
RMS_NORM_MUL RMS_NORM(2048,1,1,1): 73 x 11.504 us = 839.803 us
ROPE: 36 x 4.704 us = 169.362 us
ROPE_VIEW_SET_ROWS ROPE: 36 x 5.429 us = 195.447 us
SET_ROWS: 36 x 5.291 us = 190.505 us
Total time: 34340.3 us.
----------------
Vulkan Timings:
ADD: 1 x 5.781 us = 5.781 us
FLASH_ATTN_EXT dst(128,16,1,1),  q(128,1,16,1),  k(128,256,2,1),  v(128,256,2,1),  m(256,1,1,1): 36 x 58.808 us = 2117.12 us (35.6605 GFLOPS/s)
GET_ROWS: 2 x 3.984 us = 7.968 us
GLU: 36 x 4.132 us = 148.784 us
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=11008: 18 x 52.505 us = 945.094 us (858.709 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 71 x 14.67 us = 1041.63 us (571.646 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=256 n=1 k=2048: 54 x 6.159 us = 332.622 us (170.191 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=2048 n=1 k=11008: 18 x 67.467 us = 1214.42 us (668.27 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=256 n=1 k=2048: 18 x 11.614 us = 209.055 us (90.2622 GFLOPS/s)
MUL_MAT_VEC q4_K m=11008 n=1 k=2048: 72 x 42.628 us = 3069.24 us (1057.46 GFLOPS/s)
MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 1 x 13.802 us = 13.802 us (607.634 GFLOPS/s)
MUL_MAT_VEC q6_K m=151936 n=1 k=2048: 1 x 980.364 us = 980.364 us (634.64 GFLOPS/s)
RMS_NORM_MUL RMS_NORM(2048,1,1,1): 73 x 11.429 us = 834.383 us
ROPE: 36 x 4.499 us = 161.966 us
ROPE_VIEW_SET_ROWS ROPE: 36 x 9.838 us = 354.203 us
SET_ROWS: 36 x 5.565 us = 200.344 us
Total time: 11636.8 us.
----------------
Vulkan Timings:
ADD: 1 x 5.781 us = 5.781 us
FLASH_ATTN_EXT dst(128,16,1,1),  q(128,1,16,1),  k(128,256,2,1),  v(128,256,2,1),  m(256,1,1,1): 36 x 62.15 us = 2237.43 us (33.7429 GFLOPS/s)
GET_ROWS: 2 x 4.088 us = 8.176 us
GLU: 36 x 4.391 us = 158.11 us
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=11008: 18 x 52.956 us = 953.22 us (851.389 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 71 x 17.093 us = 1213.67 us (490.617 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=256 n=1 k=2048: 54 x 8.465 us = 457.152 us (123.83 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=2048 n=1 k=11008: 18 x 58.448 us = 1052.08 us (771.391 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=256 n=1 k=2048: 18 x 11.365 us = 204.574 us (92.2393 GFLOPS/s)
MUL_MAT_VEC q4_K m=11008 n=1 k=2048: 72 x 46.368 us = 3338.56 us (972.155 GFLOPS/s)
MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 1 x 14.427 us = 14.427 us (581.31 GFLOPS/s)
MUL_MAT_VEC q6_K m=151936 n=1 k=2048: 1 x 1064.53 us = 1064.53 us (584.462 GFLOPS/s)
RMS_NORM_MUL RMS_NORM(2048,1,1,1): 73 x 13.005 us = 949.389 us
ROPE: 36 x 4.827 us = 173.789 us
ROPE_VIEW_SET_ROWS ROPE: 36 x 5.647 us = 203.315 us
SET_ROWS: 36 x 5.679 us = 204.46 us
Total time: 12238.7 us.
----------------
Vulkan Timings:
ADD: 1 x 5.677 us = 5.677 us
FLASH_ATTN_EXT dst(128,16,1,1),  q(128,1,16,1),  k(128,256,2,1),  v(128,256,2,1),  m(256,1,1,1): 36 x 54.979 us = 1979.25 us (38.1444 GFLOPS/s)
GET_ROWS: 2 x 3.984 us = 7.968 us
GLU: 36 x 4.25 us = 153.001 us
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=11008: 18 x 52.653 us = 947.755 us (856.298 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 71 x 15.029 us = 1067.1 us (558.003 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=256 n=1 k=2048: 54 x 6.264 us = 338.305 us (167.332 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=2048 n=1 k=11008: 18 x 64.455 us = 1160.2 us (699.5 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=256 n=1 k=2048: 18 x 11.408 us = 205.356 us (91.888 GFLOPS/s)
MUL_MAT_VEC q4_K m=11008 n=1 k=2048: 72 x 46.165 us = 3323.93 us (976.434 GFLOPS/s)
MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 1 x 13.958 us = 13.958 us (600.843 GFLOPS/s)
MUL_MAT_VEC q6_K m=151936 n=1 k=2048: 1 x 1078.44 us = 1078.44 us (576.926 GFLOPS/s)
RMS_NORM_MUL RMS_NORM(2048,1,1,1): 73 x 16.112 us = 1176.21 us
ROPE: 36 x 4.432 us = 159.568 us
ROPE_VIEW_SET_ROWS ROPE: 36 x 5.505 us = 198.213 us
SET_ROWS: 36 x 5.306 us = 191.024 us
Total time: 12006 us.
----------------
Vulkan Timings:
ADD: 1 x 5.625 us = 5.625 us
FLASH_ATTN_EXT dst(128,16,1,1),  q(128,1,16,1),  k(128,256,2,1),  v(128,256,2,1),  m(256,1,1,1): 36 x 62.298 us = 2242.74 us (33.663 GFLOPS/s)
GET_ROWS: 2 x 4.088 us = 8.176 us
GLU: 36 x 4.223 us = 152.062 us
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=11008: 18 x 52.777 us = 949.992 us (854.282 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 71 x 16.039 us = 1138.77 us (522.885 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=256 n=1 k=2048: 54 x 6.165 us = 332.936 us (170.031 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=2048 n=1 k=11008: 18 x 66.408 us = 1195.35 us (678.929 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=256 n=1 k=2048: 18 x 11.839 us = 213.116 us (88.5422 GFLOPS/s)
MUL_MAT_VEC q4_K m=11008 n=1 k=2048: 72 x 46.016 us = 3313.2 us (979.597 GFLOPS/s)
MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 1 x 14.218 us = 14.218 us (589.855 GFLOPS/s)
MUL_MAT_VEC q6_K m=151936 n=1 k=2048: 1 x 982.864 us = 982.864 us (633.025 GFLOPS/s)
RMS_NORM_MUL RMS_NORM(2048,1,1,1): 73 x 11.347 us = 828.4 us
ROPE: 36 x 4.584 us = 165.039 us
ROPE_VIEW_SET_ROWS ROPE: 36 x 5.701 us = 205.243 us
SET_ROWS: 36 x 5.491 us = 197.693 us
Total time: 11945.4 us.
----------------
Vulkan Timings:
ADD: 1 x 5.833 us = 5.833 us
FLASH_ATTN_EXT dst(128,16,1,1),  q(128,1,16,1),  k(128,256,2,1),  v(128,256,2,1),  m(256,1,1,1): 36 x 62.265 us = 2241.55 us (33.681 GFLOPS/s)
GET_ROWS: 2 x 4.062 us = 8.124 us
GLU: 36 x 4.193 us = 150.973 us
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=11008: 18 x 52.395 us = 943.117 us (860.509 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 71 x 14.769 us = 1048.61 us (567.842 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=256 n=1 k=2048: 54 x 10.087 us = 544.706 us (103.926 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=2048 n=1 k=11008: 18 x 64.614 us = 1163.06 us (697.778 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=256 n=1 k=2048: 18 x 11.524 us = 207.438 us (90.9658 GFLOPS/s)
MUL_MAT_VEC q4_K m=11008 n=1 k=2048: 72 x 42.729 us = 3076.53 us (1054.95 GFLOPS/s)
MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 1 x 13.958 us = 13.958 us (600.843 GFLOPS/s)
MUL_MAT_VEC q6_K m=151936 n=1 k=2048: 1 x 1115.36 us = 1115.36 us (557.825 GFLOPS/s)
RMS_NORM_MUL RMS_NORM(2048,1,1,1): 73 x 11.218 us = 818.97 us
ROPE: 36 x 4.81 us = 173.162 us
ROPE_VIEW_SET_ROWS ROPE: 36 x 5.869 us = 211.285 us
SET_ROWS: 36 x 5.599 us = 201.597 us
Total time: 11924.3 us.
----------------
Vulkan Timings:
ADD: 1 x 5.781 us = 5.781 us
FLASH_ATTN_EXT dst(128,16,1,1),  q(128,1,16,1),  k(128,256,2,1),  v(128,256,2,1),  m(256,1,1,1): 36 x 59.886 us = 2155.92 us (35.0187 GFLOPS/s)
GET_ROWS: 2 x 4.114 us = 8.228 us
GLU: 36 x 4.271 us = 153.788 us
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=11008: 18 x 63.593 us = 1144.68 us (708.986 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 71 x 16.612 us = 1179.5 us (504.83 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=256 n=1 k=2048: 54 x 6.133 us = 331.219 us (170.912 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=2048 n=1 k=11008: 18 x 58.83 us = 1058.95 us (766.383 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=256 n=1 k=2048: 18 x 11.593 us = 208.69 us (90.42 GFLOPS/s)
MUL_MAT_VEC q4_K m=11008 n=1 k=2048: 72 x 45.197 us = 3254.18 us (997.361 GFLOPS/s)
MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 1 x 13.958 us = 13.958 us (600.843 GFLOPS/s)
MUL_MAT_VEC q6_K m=151936 n=1 k=2048: 1 x 1129.17 us = 1129.17 us (551.007 GFLOPS/s)
RMS_NORM_MUL RMS_NORM(2048,1,1,1): 73 x 11.378 us = 830.639 us
ROPE: 36 x 4.632 us = 166.755 us
ROPE_VIEW_SET_ROWS ROPE: 36 x 5.492 us = 197.744 us
SET_ROWS: 36 x 5.235 us = 188.476 us
Total time: 12027.7 us.
----------------
Vulkan Timings:
ADD: 1 x 5.781 us = 5.781 us
FLASH_ATTN_EXT dst(128,16,1,1),  q(128,1,16,1),  k(128,256,2,1),  v(128,256,2,1),  m(256,1,1,1): 36 x 59.143 us = 2129.15 us (35.4589 GFLOPS/s)
GET_ROWS: 2 x 3.984 us = 7.968 us
GLU: 36 x 4.313 us = 155.293 us
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=11008: 18 x 52.545 us = 945.826 us (858.045 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 71 x 18.602 us = 1320.74 us (450.842 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=256 n=1 k=2048: 54 x 8.601 us = 464.5 us (121.871 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=2048 n=1 k=11008: 18 x 59.672 us = 1074.11 us (755.569 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=256 n=1 k=2048: 18 x 11.292 us = 203.273 us (92.8296 GFLOPS/s)
MUL_MAT_VEC q4_K m=11008 n=1 k=2048: 72 x 46.551 us = 3351.69 us (968.348 GFLOPS/s)
MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 1 x 13.802 us = 13.802 us (607.634 GFLOPS/s)
MUL_MAT_VEC q6_K m=151936 n=1 k=2048: 1 x 1041.93 us = 1041.93 us (597.142 GFLOPS/s)
RMS_NORM_MUL RMS_NORM(2048,1,1,1): 73 x 11.349 us = 828.501 us
ROPE: 36 x 4.543 us = 163.58 us
ROPE_VIEW_SET_ROWS ROPE: 36 x 5.602 us = 201.702 us
SET_ROWS: 36 x 5.427 us = 195.4 us
Total time: 12103.2 us.
----------------
Vulkan Timings:
ADD: 1 x 5.833 us = 5.833 us
FLASH_ATTN_EXT dst(128,16,1,1),  q(128,1,16,1),  k(128,256,2,1),  v(128,256,2,1),  m(256,1,1,1): 36 x 60.006 us = 2160.24 us (34.9486 GFLOPS/s)
GET_ROWS: 2 x 4.088 us = 8.176 us
GLU: 36 x 7.33 us = 263.891 us
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=11008: 18 x 54.354 us = 978.379 us (829.495 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 71 x 14.699 us = 1043.66 us (570.534 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=256 n=1 k=2048: 54 x 6.229 us = 336.376 us (168.292 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=2048 n=1 k=11008: 18 x 65.5 us = 1179 us (688.345 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=256 n=1 k=2048: 18 x 12.004 us = 216.086 us (87.3252 GFLOPS/s)
MUL_MAT_VEC q4_K m=11008 n=1 k=2048: 72 x 46.033 us = 3314.39 us (979.244 GFLOPS/s)
MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 1 x 13.958 us = 13.958 us (600.843 GFLOPS/s)
MUL_MAT_VEC q6_K m=151936 n=1 k=2048: 1 x 1079.38 us = 1079.38 us (576.424 GFLOPS/s)
RMS_NORM_MUL RMS_NORM(2048,1,1,1): 73 x 11.26 us = 822.043 us
ROPE: 36 x 4.497 us = 161.911 us
ROPE_VIEW_SET_ROWS ROPE: 36 x 5.695 us = 205.035 us
SET_ROWS: 36 x 5.469 us = 196.908 us
Total time: 11985.3 us.
----------------
Vulkan Timings:
ADD: 1 x 5.729 us = 5.729 us
FLASH_ATTN_EXT dst(128,16,1,1),  q(128,1,16,1),  k(128,256,2,1),  v(128,256,2,1),  m(256,1,1,1): 36 x 56.009 us = 2016.34 us (37.4429 GFLOPS/s)
GET_ROWS: 2 x 4.14 us = 8.28 us
GLU: 36 x 4.36 us = 156.962 us
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=11008: 18 x 60.772 us = 1093.9 us (741.898 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 71 x 14.649 us = 1040.12 us (572.476 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=256 n=1 k=2048: 54 x 6.122 us = 330.594 us (171.235 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=2048 n=1 k=11008: 18 x 77.499 us = 1394.99 us (581.767 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=256 n=1 k=2048: 18 x 11.77 us = 211.868 us (89.0638 GFLOPS/s)
MUL_MAT_VEC q4_K m=11008 n=1 k=2048: 72 x 45.772 us = 3295.59 us (984.829 GFLOPS/s)
MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 1 x 14.01 us = 14.01 us (598.612 GFLOPS/s)
MUL_MAT_VEC q6_K m=151936 n=1 k=2048: 1 x 982.447 us = 982.447 us (633.294 GFLOPS/s)
RMS_NORM_MUL RMS_NORM(2048,1,1,1): 73 x 11.867 us = 866.314 us
ROPE: 36 x 4.619 us = 166.286 us
ROPE_VIEW_SET_ROWS ROPE: 36 x 5.707 us = 205.454 us
SET_ROWS: 36 x 5.481 us = 197.328 us
Total time: 11986.2 us.
----------------
Vulkan Timings:
ADD: 1 x 5.885 us = 5.885 us
FLASH_ATTN_EXT dst(128,16,1,1),  q(128,1,16,1),  k(128,256,2,1),  v(128,256,2,1),  m(256,1,1,1): 36 x 54.768 us = 1971.65 us (38.2915 GFLOPS/s)
GET_ROWS: 2 x 3.958 us = 7.916 us
GLU: 36 x 4.063 us = 146.285 us
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=11008: 18 x 52.632 us = 947.389 us (856.629 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 71 x 14.81 us = 1051.53 us (566.266 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=256 n=1 k=2048: 54 x 6.175 us = 333.453 us (169.767 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=2048 n=1 k=11008: 18 x 58.813 us = 1058.64 us (766.609 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=256 n=1 k=2048: 18 x 11.211 us = 201.815 us (93.5003 GFLOPS/s)
MUL_MAT_VEC q4_K m=11008 n=1 k=2048: 72 x 42.408 us = 3053.4 us (1062.94 GFLOPS/s)
MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 1 x 13.958 us = 13.958 us (600.843 GFLOPS/s)
MUL_MAT_VEC q6_K m=151936 n=1 k=2048: 1 x 979.687 us = 979.687 us (635.078 GFLOPS/s)
RMS_NORM_MUL RMS_NORM(2048,1,1,1): 73 x 10.839 us = 791.256 us
ROPE: 36 x 4.392 us = 158.113 us
ROPE_VIEW_SET_ROWS ROPE: 36 x 5.514 us = 198.525 us
SET_ROWS: 36 x 5.206 us = 187.431 us
Total time: 11106.9 us.
----------------
Vulkan Timings:
ADD: 1 x 5.833 us = 5.833 us
FLASH_ATTN_EXT dst(128,16,1,1),  q(128,1,16,1),  k(128,256,2,1),  v(128,256,2,1),  m(256,1,1,1): 36 x 55.29 us = 1990.45 us (37.9298 GFLOPS/s)
GET_ROWS: 2 x 4.114 us = 8.228 us
GLU: 36 x 4.115 us = 148.159 us
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=11008: 18 x 52.67 us = 948.064 us (856.019 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 71 x 14.613 us = 1037.57 us (573.884 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=256 n=1 k=2048: 54 x 6.155 us = 332.413 us (170.298 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=2048 n=1 k=11008: 18 x 58.402 us = 1051.24 us (772.003 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=256 n=1 k=2048: 18 x 11.339 us = 204.105 us (92.4512 GFLOPS/s)
MUL_MAT_VEC q4_K m=11008 n=1 k=2048: 72 x 42.666 us = 3072 us (1056.51 GFLOPS/s)
MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 1 x 14.791 us = 14.791 us (567.004 GFLOPS/s)
MUL_MAT_VEC q6_K m=151936 n=1 k=2048: 1 x 980.104 us = 980.104 us (634.808 GFLOPS/s)
RMS_NORM_MUL RMS_NORM(2048,1,1,1): 73 x 11.432 us = 834.546 us
ROPE: 36 x 4.355 us = 156.811 us
ROPE_VIEW_SET_ROWS ROPE: 36 x 5.54 us = 199.462 us
SET_ROWS: 36 x 5.472 us = 197.012 us
Total time: 11180.8 us.
----------------
Vulkan Timings:
ADD: 1 x 5.833 us = 5.833 us
FLASH_ATTN_EXT dst(128,16,1,1),  q(128,1,16,1),  k(128,256,2,1),  v(128,256,2,1),  m(256,1,1,1): 36 x 55.57 us = 2000.56 us (37.7383 GFLOPS/s)
GET_ROWS: 2 x 4.062 us = 8.124 us
GLU: 36 x 4.008 us = 144.306 us
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=11008: 18 x 52.681 us = 948.273 us (855.831 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 71 x 14.511 us = 1030.33 us (577.916 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=256 n=1 k=2048: 54 x 6.15 us = 332.101 us (170.458 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=2048 n=1 k=11008: 18 x 58.911 us = 1060.41 us (765.329 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=256 n=1 k=2048: 18 x 11.229 us = 202.128 us (93.3555 GFLOPS/s)
MUL_MAT_VEC q4_K m=11008 n=1 k=2048: 72 x 42.662 us = 3071.68 us (1056.62 GFLOPS/s)
MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 1 x 13.697 us = 13.697 us (612.292 GFLOPS/s)
MUL_MAT_VEC q6_K m=151936 n=1 k=2048: 1 x 979.583 us = 979.583 us (635.146 GFLOPS/s)
RMS_NORM_MUL RMS_NORM(2048,1,1,1): 73 x 11.153 us = 814.229 us
ROPE: 36 x 4.393 us = 158.167 us
ROPE_VIEW_SET_ROWS ROPE: 36 x 5.388 us = 193.992 us
SET_ROWS: 36 x 5.063 us = 182.276 us
Total time: 11145.7 us.
----------------
Vulkan Timings:
ADD: 1 x 5.781 us = 5.781 us
FLASH_ATTN_EXT dst(128,16,1,1),  q(128,1,16,1),  k(128,256,2,1),  v(128,256,2,1),  m(256,1,1,1): 36 x 59.739 us = 2150.61 us (35.1052 GFLOPS/s)
GET_ROWS: 2 x 4.14 us = 8.28 us
GLU: 36 x 4.083 us = 147.012 us
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=11008: 18 x 52.707 us = 948.743 us (855.407 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 71 x 14.643 us = 1039.65 us (572.734 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=256 n=1 k=2048: 54 x 6.148 us = 331.997 us (170.511 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=2048 n=1 k=11008: 18 x 59.198 us = 1065.57 us (761.625 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=256 n=1 k=2048: 18 x 11.339 us = 204.106 us (92.4508 GFLOPS/s)
MUL_MAT_VEC q4_K m=11008 n=1 k=2048: 72 x 42.278 us = 3044.03 us (1066.22 GFLOPS/s)
MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 1 x 14.427 us = 14.427 us (581.31 GFLOPS/s)
MUL_MAT_VEC q6_K m=151936 n=1 k=2048: 1 x 980.416 us = 980.416 us (634.606 GFLOPS/s)
RMS_NORM_MUL RMS_NORM(2048,1,1,1): 73 x 11.389 us = 831.418 us
ROPE: 36 x 4.488 us = 161.6 us
ROPE_VIEW_SET_ROWS ROPE: 36 x 5.659 us = 203.733 us
SET_ROWS: 36 x 5.627 us = 202.583 us
Total time: 11339.9 us.
----------------
Vulkan Timings:
ADD: 1 x 5.833 us = 5.833 us
FLASH_ATTN_EXT dst(128,16,1,1),  q(128,1,16,1),  k(128,256,2,1),  v(128,256,2,1),  m(256,1,1,1): 36 x 55.165 us = 1985.97 us (38.0153 GFLOPS/s)
GET_ROWS: 2 x 4.062 us = 8.124 us
GLU: 36 x 4.089 us = 147.221 us
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=11008: 18 x 52.435 us = 943.847 us (859.844 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 71 x 14.568 us = 1034.39 us (575.646 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=256 n=1 k=2048: 54 x 6.151 us = 332.203 us (170.406 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=2048 n=1 k=11008: 18 x 59.056 us = 1063.01 us (763.454 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=256 n=1 k=2048: 18 x 11.264 us = 202.752 us (93.0682 GFLOPS/s)
MUL_MAT_VEC q4_K m=11008 n=1 k=2048: 72 x 42.504 us = 3060.33 us (1060.54 GFLOPS/s)
MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 1 x 13.854 us = 13.854 us (605.353 GFLOPS/s)
MUL_MAT_VEC q6_K m=151936 n=1 k=2048: 1 x 980.937 us = 980.937 us (634.269 GFLOPS/s)
RMS_NORM_MUL RMS_NORM(2048,1,1,1): 73 x 10.945 us = 799.022 us
ROPE: 36 x 4.335 us = 156.085 us
ROPE_VIEW_SET_ROWS ROPE: 36 x 5.513 us = 198.471 us
SET_ROWS: 36 x 5.272 us = 189.827 us
Total time: 11121.9 us.
----------------
Vulkan Timings:
ADD: 1 x 5.781 us = 5.781 us
FLASH_ATTN_EXT dst(128,16,1,1),  q(128,1,16,1),  k(128,256,2,1),  v(128,256,2,1),  m(256,1,1,1): 36 x 55.498 us = 1997.95 us (37.7875 GFLOPS/s)
GET_ROWS: 2 x 4.14 us = 8.28 us
GLU: 36 x 4.054 us = 145.973 us
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=11008: 18 x 52.757 us = 949.627 us (854.61 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 71 x 14.525 us = 1031.32 us (577.362 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=256 n=1 k=2048: 54 x 6.172 us = 333.297 us (169.846 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=2048 n=1 k=11008: 18 x 59.493 us = 1070.88 us (757.846 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=256 n=1 k=2048: 18 x 11.356 us = 204.419 us (92.3092 GFLOPS/s)
MUL_MAT_VEC q4_K m=11008 n=1 k=2048: 72 x 42.262 us = 3042.89 us (1066.62 GFLOPS/s)
MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 1 x 15 us = 15 us (559.104 GFLOPS/s)
MUL_MAT_VEC q6_K m=151936 n=1 k=2048: 1 x 980.781 us = 980.781 us (634.37 GFLOPS/s)
RMS_NORM_MUL RMS_NORM(2048,1,1,1): 73 x 11.136 us = 812.981 us
ROPE: 36 x 4.415 us = 158.948 us
ROPE_VIEW_SET_ROWS ROPE: 36 x 5.615 us = 202.168 us
SET_ROWS: 36 x 5.388 us = 193.992 us
Total time: 11154.3 us.
----------------
Vulkan Timings:
ADD: 1 x 5.833 us = 5.833 us
FLASH_ATTN_EXT dst(128,16,1,1),  q(128,1,16,1),  k(128,256,2,1),  v(128,256,2,1),  m(256,1,1,1): 36 x 55.274 us = 1989.88 us (37.9408 GFLOPS/s)
GET_ROWS: 2 x 4.062 us = 8.124 us
GLU: 36 x 4.046 us = 145.66 us
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=11008: 18 x 52.684 us = 948.326 us (855.783 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 71 x 14.525 us = 1031.32 us (577.363 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=256 n=1 k=2048: 54 x 6.136 us = 331.372 us (170.833 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=2048 n=1 k=11008: 18 x 58.541 us = 1053.74 us (770.168 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=256 n=1 k=2048: 18 x 11.223 us = 202.023 us (93.404 GFLOPS/s)
MUL_MAT_VEC q4_K m=11008 n=1 k=2048: 72 x 42.417 us = 3054.08 us (1062.71 GFLOPS/s)
MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 1 x 13.593 us = 13.593 us (616.976 GFLOPS/s)
MUL_MAT_VEC q6_K m=151936 n=1 k=2048: 1 x 980.625 us = 980.625 us (634.471 GFLOPS/s)
RMS_NORM_MUL RMS_NORM(2048,1,1,1): 73 x 11.286 us = 823.919 us
ROPE: 36 x 4.371 us = 157.384 us
ROPE_VIEW_SET_ROWS ROPE: 36 x 5.608 us = 201.91 us
SET_ROWS: 36 x 5.462 us = 196.649 us
Total time: 11144.4 us.
----------------
Vulkan Timings:
ADD: 1 x 5.781 us = 5.781 us
FLASH_ATTN_EXT dst(128,16,1,1),  q(128,1,16,1),  k(128,256,2,1),  v(128,256,2,1),  m(256,1,1,1): 36 x 59.38 us = 2137.69 us (35.3172 GFLOPS/s)
GET_ROWS: 2 x 4.14 us = 8.28 us
GLU: 36 x 4.072 us = 146.597 us
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=11008: 18 x 52.496 us = 944.939 us (858.85 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 71 x 14.659 us = 1040.86 us (572.074 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=256 n=1 k=2048: 54 x 6.139 us = 331.527 us (170.753 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=2048 n=1 k=11008: 18 x 58.651 us = 1055.72 us (768.726 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=256 n=1 k=2048: 18 x 11.278 us = 203.013 us (92.9485 GFLOPS/s)
MUL_MAT_VEC q4_K m=11008 n=1 k=2048: 72 x 42.477 us = 3058.35 us (1061.22 GFLOPS/s)
MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 1 x 14.375 us = 14.375 us (583.413 GFLOPS/s)
MUL_MAT_VEC q6_K m=151936 n=1 k=2048: 1 x 980.781 us = 980.781 us (634.37 GFLOPS/s)
RMS_NORM_MUL RMS_NORM(2048,1,1,1): 73 x 11.266 us = 822.461 us
ROPE: 36 x 4.393 us = 158.164 us
ROPE_VIEW_SET_ROWS ROPE: 36 x 5.544 us = 199.618 us
SET_ROWS: 36 x 5.32 us = 191.545 us
Total time: 11299.7 us.
----------------
Vulkan Timings:
ADD: 1 x 5.833 us = 5.833 us
FLASH_ATTN_EXT dst(128,16,1,1),  q(128,1,16,1),  k(128,256,2,1),  v(128,256,2,1),  m(256,1,1,1): 36 x 55.031 us = 1981.13 us (38.1083 GFLOPS/s)
GET_ROWS: 2 x 4.114 us = 8.228 us
GLU: 36 x 4.053 us = 145.92 us
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=11008: 18 x 52.433 us = 943.795 us (859.891 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 71 x 14.471 us = 1027.47 us (579.528 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=256 n=1 k=2048: 54 x 6.165 us = 332.936 us (170.031 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=2048 n=1 k=11008: 18 x 58.752 us = 1057.55 us (767.401 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=256 n=1 k=2048: 18 x 11.194 us = 201.501 us (93.646 GFLOPS/s)
MUL_MAT_VEC q4_K m=11008 n=1 k=2048: 72 x 42.762 us = 3078.88 us (1054.15 GFLOPS/s)
MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 1 x 14.114 us = 14.114 us (594.202 GFLOPS/s)
MUL_MAT_VEC q6_K m=151936 n=1 k=2048: 1 x 980.416 us = 980.416 us (634.606 GFLOPS/s)
RMS_NORM_MUL RMS_NORM(2048,1,1,1): 73 x 11.083 us = 809.123 us
ROPE: 36 x 4.393 us = 158.166 us
ROPE_VIEW_SET_ROWS ROPE: 36 x 5.453 us = 196.337 us
SET_ROWS: 36 x 5.2 us = 187.22 us
Total time: 11128.6 us.
----------------
Vulkan Timings:
ADD: 1 x 5.781 us = 5.781 us
FLASH_ATTN_EXT dst(128,16,1,1),  q(128,1,16,1),  k(128,256,2,1),  v(128,256,2,1),  m(256,1,1,1): 36 x 55.081 us = 1982.95 us (38.0733 GFLOPS/s)
GET_ROWS: 2 x 4.114 us = 8.228 us
GLU: 36 x 4.034 us = 145.24 us
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=11008: 18 x 52.58 us = 946.45 us (857.479 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 71 x 14.568 us = 1034.34 us (575.675 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=256 n=1 k=2048: 54 x 6.136 us = 331.371 us (170.834 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=2048 n=1 k=11008: 18 x 58.911 us = 1060.41 us (765.328 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=256 n=1 k=2048: 18 x 11.177 us = 201.189 us (93.7912 GFLOPS/s)
MUL_MAT_VEC q4_K m=11008 n=1 k=2048: 72 x 42.417 us = 3054.08 us (1062.71 GFLOPS/s)
MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 1 x 14.114 us = 14.114 us (594.202 GFLOPS/s)
MUL_MAT_VEC q6_K m=151936 n=1 k=2048: 1 x 980.781 us = 980.781 us (634.37 GFLOPS/s)
RMS_NORM_MUL RMS_NORM(2048,1,1,1): 73 x 10.985 us = 801.938 us
ROPE: 36 x 4.379 us = 157.645 us
ROPE_VIEW_SET_ROWS ROPE: 36 x 5.511 us = 198.422 us
SET_ROWS: 36 x 5.339 us = 192.221 us
Total time: 11115.2 us.
----------------
Vulkan Timings:
ADD: 1 x 5.729 us = 5.729 us
FLASH_ATTN_EXT dst(128,16,1,1),  q(128,1,16,1),  k(128,256,2,1),  v(128,256,2,1),  m(256,1,1,1): 36 x 55.285 us = 1990.3 us (37.9328 GFLOPS/s)
GET_ROWS: 2 x 4.14 us = 8.28 us
GLU: 36 x 4.047 us = 145.711 us
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=11008: 18 x 52.505 us = 945.095 us (858.708 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 71 x 14.593 us = 1036.16 us (574.665 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=256 n=1 k=2048: 54 x 6.123 us = 330.693 us (171.184 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=2048 n=1 k=11008: 18 x 58.917 us = 1060.51 us (765.252 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=256 n=1 k=2048: 18 x 11.162 us = 200.929 us (93.9126 GFLOPS/s)
MUL_MAT_VEC q4_K m=11008 n=1 k=2048: 72 x 42.463 us = 3057.36 us (1061.57 GFLOPS/s)
MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 1 x 14.062 us = 14.062 us (596.399 GFLOPS/s)
MUL_MAT_VEC q6_K m=151936 n=1 k=2048: 1 x 1143.64 us = 1143.64 us (544.031 GFLOPS/s)
RMS_NORM_MUL RMS_NORM(2048,1,1,1): 73 x 10.936 us = 798.344 us
ROPE: 36 x 4.422 us = 159.21 us
ROPE_VIEW_SET_ROWS ROPE: 36 x 5.537 us = 199.356 us
SET_ROWS: 36 x 5.453 us = 196.335 us
Total time: 11291.7 us.
----------------
Vulkan Timings:
ADD: 1 x 5.885 us = 5.885 us
FLASH_ATTN_EXT dst(128,16,1,1),  q(128,1,16,1),  k(128,256,2,1),  v(128,256,2,1),  m(256,1,1,1): 36 x 54.989 us = 1979.62 us (38.1374 GFLOPS/s)
GET_ROWS: 2 x 4.114 us = 8.228 us
GLU: 36 x 4.034 us = 145.24 us
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=11008: 18 x 52.829 us = 950.929 us (853.44 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 71 x 14.593 us = 1036.11 us (574.691 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=256 n=1 k=2048: 54 x 6.115 us = 330.226 us (171.426 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=2048 n=1 k=11008: 18 x 58.879 us = 1059.84 us (765.743 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=256 n=1 k=2048: 18 x 11.252 us = 202.543 us (93.1642 GFLOPS/s)
MUL_MAT_VEC q4_K m=11008 n=1 k=2048: 72 x 42.399 us = 3052.73 us (1063.18 GFLOPS/s)
MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 1 x 13.906 us = 13.906 us (603.089 GFLOPS/s)
MUL_MAT_VEC q6_K m=151936 n=1 k=2048: 1 x 979.947 us = 979.947 us (634.91 GFLOPS/s)
RMS_NORM_MUL RMS_NORM(2048,1,1,1): 73 x 11.172 us = 815.587 us
ROPE: 36 x 4.313 us = 155.302 us
ROPE_VIEW_SET_ROWS ROPE: 36 x 5.479 us = 197.272 us
SET_ROWS: 36 x 5.178 us = 186.439 us
Total time: 11119.8 us.
----------------
Vulkan Timings:
ADD: 1 x 5.781 us = 5.781 us
FLASH_ATTN_EXT dst(128,16,1,1),  q(128,1,16,1),  k(128,256,2,1),  v(128,256,2,1),  m(256,1,1,1): 36 x 55.338 us = 1992.17 us (37.8971 GFLOPS/s)
GET_ROWS: 2 x 4.114 us = 8.228 us
GLU: 36 x 4.059 us = 146.129 us
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=11008: 18 x 52.461 us = 944.314 us (859.419 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 71 x 14.568 us = 1034.34 us (575.676 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=256 n=1 k=2048: 54 x 6.149 us = 332.099 us (170.459 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=2048 n=1 k=11008: 18 x 58.628 us = 1055.31 us (769.03 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=256 n=1 k=2048: 18 x 11.281 us = 203.063 us (92.9256 GFLOPS/s)
MUL_MAT_VEC q4_K m=11008 n=1 k=2048: 72 x 42.393 us = 3052.31 us (1063.32 GFLOPS/s)
MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 1 x 13.958 us = 13.958 us (600.843 GFLOPS/s)
MUL_MAT_VEC q6_K m=151936 n=1 k=2048: 1 x 979.531 us = 979.531 us (635.179 GFLOPS/s)
RMS_NORM_MUL RMS_NORM(2048,1,1,1): 73 x 11.308 us = 825.531 us
ROPE: 36 x 4.438 us = 159.782 us
ROPE_VIEW_SET_ROWS ROPE: 36 x 5.517 us = 198.629 us
SET_ROWS: 36 x 5.427 us = 195.398 us
Total time: 11146.6 us.
----------------
Vulkan Timings:
ADD: 1 x 5.833 us = 5.833 us
FLASH_ATTN_EXT dst(128,16,1,1),  q(128,1,16,1),  k(128,256,2,1),  v(128,256,2,1),  m(256,1,1,1): 36 x 55.118 us = 1984.25 us (38.0483 GFLOPS/s)
GET_ROWS: 2 x 4.114 us = 8.228 us
GLU: 36 x 4.041 us = 145.504 us
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=11008: 18 x 52.615 us = 947.074 us (856.914 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 71 x 14.591 us = 1036.01 us (574.75 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=256 n=1 k=2048: 54 x 6.133 us = 331.213 us (170.915 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=2048 n=1 k=11008: 18 x 58.483 us = 1052.7 us (770.933 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=256 n=1 k=2048: 18 x 11.133 us = 200.407 us (94.1572 GFLOPS/s)
MUL_MAT_VEC q4_K m=11008 n=1 k=2048: 72 x 42.499 us = 3059.97 us (1060.66 GFLOPS/s)
MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 1 x 13.645 us = 13.645 us (614.625 GFLOPS/s)
MUL_MAT_VEC q6_K m=151936 n=1 k=2048: 1 x 981.041 us = 981.041 us (634.202 GFLOPS/s)
RMS_NORM_MUL RMS_NORM(2048,1,1,1): 73 x 11.368 us = 829.907 us
ROPE: 36 x 4.354 us = 156.759 us
ROPE_VIEW_SET_ROWS ROPE: 36 x 5.42 us = 195.138 us
SET_ROWS: 36 x 5.164 us = 185.919 us
Total time: 11133.6 us.
----------------
Vulkan Timings:
ADD: 1 x 5.833 us = 5.833 us
FLASH_ATTN_EXT dst(128,16,1,1),  q(128,1,16,1),  k(128,256,2,1),  v(128,256,2,1),  m(256,1,1,1): 36 x 55.601 us = 2001.65 us (37.7176 GFLOPS/s)
GET_ROWS: 2 x 4.088 us = 8.176 us
GLU: 36 x 4.04 us = 145.448 us
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=11008: 18 x 52.563 us = 946.138 us (857.762 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 71 x 14.549 us = 1033.04 us (576.401 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=256 n=1 k=2048: 54 x 6.145 us = 331.837 us (170.594 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=2048 n=1 k=11008: 18 x 58.946 us = 1061.03 us (764.877 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=256 n=1 k=2048: 18 x 11.226 us = 202.074 us (93.3804 GFLOPS/s)
MUL_MAT_VEC q4_K m=11008 n=1 k=2048: 72 x 42.473 us = 3058.09 us (1061.31 GFLOPS/s)
MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 1 x 14.739 us = 14.739 us (569.005 GFLOPS/s)
MUL_MAT_VEC q6_K m=151936 n=1 k=2048: 1 x 979.635 us = 979.635 us (635.112 GFLOPS/s)
RMS_NORM_MUL RMS_NORM(2048,1,1,1): 73 x 11.204 us = 817.927 us
ROPE: 36 x 4.297 us = 154.727 us
ROPE_VIEW_SET_ROWS ROPE: 36 x 5.653 us = 203.524 us
SET_ROWS: 36 x 5.737 us = 206.541 us
Total time: 11170.4 us.
----------------
Vulkan Timings:
ADD: 1 x 5.833 us = 5.833 us
FLASH_ATTN_EXT dst(128,16,1,1),  q(128,1,16,1),  k(128,256,2,1),  v(128,256,2,1),  m(256,1,1,1): 36 x 55.121 us = 1984.36 us (38.0463 GFLOPS/s)
GET_ROWS: 2 x 4.088 us = 8.176 us
GLU: 36 x 4.049 us = 145.766 us
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=11008: 18 x 52.635 us = 947.441 us (856.582 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 71 x 14.577 us = 1035.03 us (575.295 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=256 n=1 k=2048: 54 x 6.147 us = 331.945 us (170.538 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=2048 n=1 k=11008: 18 x 59.174 us = 1065.15 us (761.922 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=256 n=1 k=2048: 18 x 11.24 us = 202.333 us (93.2609 GFLOPS/s)
MUL_MAT_VEC q4_K m=11008 n=1 k=2048: 72 x 42.467 us = 3057.67 us (1061.46 GFLOPS/s)
MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 1 x 13.802 us = 13.802 us (607.634 GFLOPS/s)
MUL_MAT_VEC q6_K m=151936 n=1 k=2048: 1 x 980 us = 980 us (634.875 GFLOPS/s)
RMS_NORM_MUL RMS_NORM(2048,1,1,1): 73 x 11.124 us = 812.094 us
ROPE: 36 x 4.351 us = 156.656 us
ROPE_VIEW_SET_ROWS ROPE: 36 x 5.393 us = 194.148 us
SET_ROWS: 36 x 5.068 us = 182.483 us
Total time: 11122.9 us.
----------------
Vulkan Timings:
ADD: 1 x 5.885 us = 5.885 us
FLASH_ATTN_EXT dst(128,16,1,1),  q(128,1,16,1),  k(128,256,2,1),  v(128,256,2,1),  m(256,1,1,1): 36 x 55.135 us = 1984.88 us (38.0363 GFLOPS/s)
GET_ROWS: 2 x 4.062 us = 8.124 us
GLU: 36 x 4.07 us = 146.543 us
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=11008: 18 x 52.531 us = 945.564 us (858.282 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 71 x 14.593 us = 1036.17 us (574.663 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=256 n=1 k=2048: 54 x 6.162 us = 332.778 us (170.111 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=2048 n=1 k=11008: 18 x 58.79 us = 1058.22 us (766.911 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=256 n=1 k=2048: 18 x 11.264 us = 202.752 us (93.0682 GFLOPS/s)
MUL_MAT_VEC q4_K m=11008 n=1 k=2048: 72 x 42.26 us = 3042.78 us (1066.66 GFLOPS/s)
MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 1 x 13.906 us = 13.906 us (603.089 GFLOPS/s)
MUL_MAT_VEC q6_K m=151936 n=1 k=2048: 1 x 979.791 us = 979.791 us (635.011 GFLOPS/s)
RMS_NORM_MUL RMS_NORM(2048,1,1,1): 73 x 10.876 us = 793.97 us
ROPE: 36 x 4.347 us = 156.5 us
ROPE_VIEW_SET_ROWS ROPE: 36 x 5.364 us = 193.106 us
SET_ROWS: 36 x 5 us = 180.034 us
Total time: 11081 us.
----------------
Vulkan Timings:
ADD: 1 x 5.937 us = 5.937 us
FLASH_ATTN_EXT dst(128,16,1,1),  q(128,1,16,1),  k(128,256,2,1),  v(128,256,2,1),  m(256,1,1,1): 36 x 55.652 us = 2003.47 us (37.6833 GFLOPS/s)
GET_ROWS: 2 x 4.036 us = 8.072 us
GLU: 36 x 4.033 us = 145.192 us
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=11008: 18 x 52.707 us = 948.741 us (855.408 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 71 x 14.492 us = 1028.98 us (578.676 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=256 n=1 k=2048: 54 x 6.174 us = 333.403 us (169.792 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=2048 n=1 k=11008: 18 x 59.137 us = 1064.47 us (762.408 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=256 n=1 k=2048: 18 x 11.24 us = 202.334 us (93.2605 GFLOPS/s)
MUL_MAT_VEC q4_K m=11008 n=1 k=2048: 72 x 42.514 us = 3061.01 us (1060.3 GFLOPS/s)
MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 1 x 14.166 us = 14.166 us (592.02 GFLOPS/s)
MUL_MAT_VEC q6_K m=151936 n=1 k=2048: 1 x 980.572 us = 980.572 us (634.505 GFLOPS/s)
RMS_NORM_MUL RMS_NORM(2048,1,1,1): 73 x 11.026 us = 804.959 us
ROPE: 36 x 4.393 us = 158.165 us
ROPE_VIEW_SET_ROWS ROPE: 36 x 5.643 us = 203.159 us
SET_ROWS: 36 x 5.621 us = 202.377 us
Total time: 11165 us.
----------------
Vulkan Timings:
ADD: 1 x 5.885 us = 5.885 us
FLASH_ATTN_EXT dst(128,16,1,1),  q(128,1,16,1),  k(128,256,2,1),  v(128,256,2,1),  m(256,1,1,1): 36 x 55.168 us = 1986.08 us (38.0134 GFLOPS/s)
GET_ROWS: 2 x 4.062 us = 8.124 us
GLU: 36 x 4.038 us = 145.401 us
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=11008: 18 x 52.499 us = 944.991 us (858.803 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 71 x 14.571 us = 1034.56 us (575.557 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=256 n=1 k=2048: 54 x 6.156 us = 332.465 us (170.271 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=2048 n=1 k=11008: 18 x 59.559 us = 1072.08 us (756.999 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=256 n=1 k=2048: 18 x 11.24 us = 202.334 us (93.2605 GFLOPS/s)
MUL_MAT_VEC q4_K m=11008 n=1 k=2048: 72 x 42.407 us = 3053.35 us (1062.96 GFLOPS/s)
MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 1 x 14.375 us = 14.375 us (583.413 GFLOPS/s)
MUL_MAT_VEC q6_K m=151936 n=1 k=2048: 1 x 980.468 us = 980.468 us (634.572 GFLOPS/s)
RMS_NORM_MUL RMS_NORM(2048,1,1,1): 73 x 11.117 us = 811.575 us
ROPE: 36 x 4.364 us = 157.124 us
ROPE_VIEW_SET_ROWS ROPE: 36 x 5.439 us = 195.814 us
SET_ROWS: 36 x 5.173 us = 186.234 us
Total time: 11130.8 us.
----------------
Vulkan Timings:
ADD: 1 x 5.833 us = 5.833 us
FLASH_ATTN_EXT dst(128,16,1,1),  q(128,1,16,1),  k(128,256,2,1),  v(128,256,2,1),  m(256,1,1,1): 36 x 54.999 us = 1979.99 us (38.1303 GFLOPS/s)
GET_ROWS: 2 x 4.036 us = 8.072 us
GLU: 36 x 4.072 us = 146.597 us
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=11008: 18 x 52.45 us = 944.106 us (859.608 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 71 x 14.563 us = 1034.03 us (575.85 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=256 n=1 k=2048: 54 x 6.147 us = 331.944 us (170.539 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=2048 n=1 k=11008: 18 x 58.833 us = 1059 us (766.345 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=256 n=1 k=2048: 18 x 11.162 us = 200.929 us (93.9126 GFLOPS/s)
MUL_MAT_VEC q4_K m=11008 n=1 k=2048: 72 x 42.605 us = 3067.62 us (1058.02 GFLOPS/s)
MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 1 x 13.75 us = 13.75 us (609.932 GFLOPS/s)
MUL_MAT_VEC q6_K m=151936 n=1 k=2048: 1 x 979.062 us = 979.062 us (635.484 GFLOPS/s)
RMS_NORM_MUL RMS_NORM(2048,1,1,1): 73 x 11.278 us = 823.346 us
ROPE: 36 x 4.381 us = 157.749 us
ROPE_VIEW_SET_ROWS ROPE: 36 x 5.443 us = 195.972 us
SET_ROWS: 36 x 5.251 us = 189.044 us
Total time: 11137 us.
----------------
Vulkan Timings:
ADD: 1 x 5.781 us = 5.781 us
FLASH_ATTN_EXT dst(128,16,1,1),  q(128,1,16,1),  k(128,256,2,1),  v(128,256,2,1),  m(256,1,1,1): 36 x 55.176 us = 1986.34 us (38.0083 GFLOPS/s)
GET_ROWS: 2 x 4.088 us = 8.176 us
GLU: 36 x 4.066 us = 146.39 us
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=11008: 18 x 52.725 us = 949.054 us (855.126 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 71 x 14.549 us = 1033.04 us (576.402 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=256 n=1 k=2048: 54 x 6.15 us = 332.152 us (170.432 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=2048 n=1 k=11008: 18 x 59.631 us = 1073.38 us (756.083 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=256 n=1 k=2048: 18 x 11.223 us = 202.022 us (93.4045 GFLOPS/s)
MUL_MAT_VEC q4_K m=11008 n=1 k=2048: 72 x 42.412 us = 3053.66 us (1062.85 GFLOPS/s)
MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 1 x 14.583 us = 14.583 us (575.092 GFLOPS/s)
MUL_MAT_VEC q6_K m=151936 n=1 k=2048: 1 x 981.25 us = 981.25 us (634.067 GFLOPS/s)
RMS_NORM_MUL RMS_NORM(2048,1,1,1): 73 x 11.15 us = 814.021 us
ROPE: 36 x 4.347 us = 156.497 us
ROPE_VIEW_SET_ROWS ROPE: 36 x 5.475 us = 197.119 us
SET_ROWS: 36 x 5.291 us = 190.503 us
Total time: 11144 us.
----------------
Vulkan Timings:
ADD: 1 x 5.885 us = 5.885 us
FLASH_ATTN_EXT dst(128,16,1,1),  q(128,1,16,1),  k(128,256,2,1),  v(128,256,2,1),  m(256,1,1,1): 36 x 55.099 us = 1983.58 us (38.0613 GFLOPS/s)
GET_ROWS: 2 x 4.062 us = 8.124 us
GLU: 36 x 4.027 us = 144.98 us
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=11008: 18 x 52.606 us = 946.919 us (857.054 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 71 x 14.62 us = 1038.04 us (573.626 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=256 n=1 k=2048: 54 x 6.175 us = 333.456 us (169.765 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=2048 n=1 k=11008: 18 x 59.038 us = 1062.7 us (763.678 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=256 n=1 k=2048: 18 x 11.223 us = 202.021 us (93.4049 GFLOPS/s)
MUL_MAT_VEC q4_K m=11008 n=1 k=2048: 72 x 42.302 us = 3045.8 us (1065.6 GFLOPS/s)
MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 1 x 13.958 us = 13.958 us (600.843 GFLOPS/s)
MUL_MAT_VEC q6_K m=151936 n=1 k=2048: 1 x 979.739 us = 979.739 us (635.045 GFLOPS/s)
RMS_NORM_MUL RMS_NORM(2048,1,1,1): 73 x 11.237 us = 820.373 us
ROPE: 36 x 4.358 us = 156.914 us
ROPE_VIEW_SET_ROWS ROPE: 36 x 5.475 us = 197.115 us
SET_ROWS: 36 x 5.31 us = 191.179 us
Total time: 11130.8 us.
----------------
Vulkan Timings:
ADD: 1 x 5.729 us = 5.729 us
FLASH_ATTN_EXT dst(128,16,1,1),  q(128,1,16,1),  k(128,256,2,1),  v(128,256,2,1),  m(256,1,1,1): 36 x 54.925 us = 1977.33 us (38.1816 GFLOPS/s)
GET_ROWS: 2 x 4.166 us = 8.332 us
GLU: 36 x 4.017 us = 144.618 us
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=11008: 18 x 52.554 us = 945.98 us (857.905 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 71 x 16.471 us = 1169.5 us (509.146 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q4_K m=256 n=1 k=2048: 54 x 6.229 us = 336.37 us (168.295 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=2048 n=1 k=11008: 18 x 59.559 us = 1072.07 us (757.001 GFLOPS/s)
MUL_MAT_ADD MUL_MAT_VEC q6_K m=256 n=1 k=2048: 18 x 11.822 us = 212.803 us (88.6724 GFLOPS/s)
MUL_MAT_VEC q4_K m=11008 n=1 k=2048: 72 x 42.412 us = 3053.72 us (1062.83 GFLOPS/s)
MUL_MAT_VEC q4_K m=2048 n=1 k=2048: 1 x 13.958 us = 13.958 us (600.843 GFLOPS/s)
MUL_MAT_VEC q6_K m=151936 n=1 k=2048: 1 x 980.781 us = 980.781 us (634.37 GFLOPS/s)
RMS_NORM_MUL RMS_NORM(2048,1,1,1): 73 x 11.354 us = 828.863 us
ROPE: 36 x 4.513 us = 162.488 us
ROPE_VIEW_SET_ROWS ROPE: 36 x 5.514 us = 198.524 us
SET_ROWS: 36 x 5.277 us = 189.982 us
Total time: 11301 us.
~~~

## Notes

Stock Windows x64 Vulkan b13269 (467be7e23), matching the B580 entry. Intel Core i5-10400F, Windows 10 build 19045, High Performance power plan, ReBAR enabled. The driver advertises KHR cooperative matrices, but llama.cpp reports `matrix cores: none`. Official Qwen2.5-3B-Instruct Q4_K_M verified against the submission template SHA-256. No tuning overrides. Local paths stripped from loader messages.

The d=0 profile contains two prompt blocks and a decode warmup. In the final 32 decode blocks, `MUL_MAT_VEC q4_K m=11008 n=1 k=2048` accounts for 27.3% of summed GPU time (72 calls/token), and `FLASH_ATTN_EXT` for 17.9%. In a separate d=4096 profile the latter reaches 30.0% during decode. For the measured 512-token prompt block its share rises from 10.6% to 71.5% (22.37 to 471.25 ms). The throughput JSON was collected with profiling disabled.

Extra control, outside the leaderboard: I also compared FA on/off/off/on on the same stock b13269 binary (five repetitions per process, ten samples per setting). At d=4096, pp2048 averaged 717.39 tokens/s on and 1402.45 off. The two opposite-order pairs showed +95.4% and +95.6% respectively. This is a single-system observation. The two paths do not produce identical distributions.

AI assistance: Codex ran the tests on physical hardware and prepared these files. The result was imported and validated locally against vk-evolve 452c2375.
