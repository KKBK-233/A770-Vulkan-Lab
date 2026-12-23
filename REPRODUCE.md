# 在 Windows 上复现

排行榜基线已经合入 [vk-evolve #64](https://github.com/AccursedGalaxy/vk-evolve/pull/64)。本页保留官方版和早期分块实验的操作方法。当前 32 列候选请使用[独立复现步骤](stage32/REPRODUCE.md)。

## 只核验数据

在全新检出的仓库根目录使用 Python 3.11 或以上版本，开启常规断言。只用标准库。整包校验应在编辑文档或重跑实验之前进行。

~~~powershell
python scripts/verify.py
~~~

脚本会校验文件摘要，逐一从纳秒样本复算平均值和标准差，再按阶段复核 6 份标准版日志、8 份 32 列候选对照日志及各组算子计时。sha256 校验清单用于发现传输差异，不提供数字签名。

## 重跑两种官方版本

在全新检出的副本运行，准备约 3 GB 空间。下载脚本调用 Windows 自带的 curl.exe，检查已记录的 SHA-256，再解压至项目目录。使用同名文件时会保留已有运行时。

~~~powershell
python scripts/fetch.py model b13269 b13633
python scripts/run.py --name local13269
python scripts/run.py --name local13633 --exe runtimes/b13633/llama-bench.exe
~~~

提交要求取自 [benchmark-submission.yml](https://github.com/AccursedGalaxy/vk-evolve/blob/452c2375315110e3be5a0e06f5fe71c7da1a561e/.github/ISSUE_TEMPLATE/benchmark-submission.yml)。模型下载文件为 2,104,932,768 字节，llama-bench 的 model_size 为 2,098,976,768 字节。脚本核验整个 GGUF 的摘要和报告中的模型参数量。

## 重新检查排行榜

使用 64 位 PowerShell 7、Visual Studio 2022 C++ 编译环境、Rust MSVC 工具链 1.89 和 Git。上游主线的渲染器已更新，旧版发布程序生成的表格会漏掉部分说明，以锁定版本为准。

~~~powershell
python scripts/fetch.py source
.\scripts\check-board.ps1
~~~

先验证原始四条，再从首轮 JSON 和独立日志导入 A770，按 B580 的形式加上硬件说明。自动渲染表格并生成补丁。在临时目录执行 git apply 后核对新增文件，并运行 leaderboard validate --check-readme。未修改上游仓库。已记录的硬件说明只适用于这次数据。

## 重跑独立算子实验

需要带验证层的 Vulkan SDK 1.4.370.0、MSVC 19.42、CMake 和 Ninja。使用本机的 SDK 环境变量，或放在 runtimes/sdk。锁定 [vk-evolve CPU 对照测试台](https://github.com/AccursedGalaxy/vk-evolve/blob/452c2375315110e3be5a0e06f5fe71c7da1a561e/harnesses/flash_attn/fa_bench.cpp) 和 [b13633 的标量着色器](https://github.com/ggml-org/llama.cpp/blob/b13633/ggml/src/ggml-vulkan/vulkan-shaders/flash_attn.comp)。使用 Vulkan 枚举的第一块 GPU，仅在它是目标 A770 时复测。使用另一个工作目录，避免覆盖现有 CSV 和基准数据。

~~~powershell
New-Item -ItemType Directory -Path ../a770-repeat
Copy-Item -Recurse scripts,metadata ../a770-repeat/
Set-Location ../a770-repeat
python scripts/fetch.py source
.\scripts\build-fa.ps1
python scripts/sweep.py
python scripts/warm.py
~~~

以上副本继续使用同一个模型时，可把已校验的 GGUF 复制到 models 目录。再次下载的命令会复用能通过摘要检查的文件。

~~~powershell
python scripts/fetch.py model b13269 b13633
python scripts/paired.py
python scripts/compare.py
python scripts/controls.py
python scripts/quality.py
~~~

每个剖析日志单独开启计时器。测试脚本不会改系统全局 GPU 配置。运行过程会写入 work 目录中的临时参考数据，包含数百 MB 的模型分布文件。

## 附加实验的编译与验证

在 REPRODUCE.md 的独立工作目录里完成模型、源代码、验证层和编译工具准备。先运行 scripts/quality.py 生成相同的合成输入。以下命令只处理实验目录中固定的 b13633 副本。

~~~powershell
python scripts/instrument.py
.\scripts\build-lab.ps1
python scripts/lab.py backend
python scripts/lab.py quality bench reference
python scripts/lab_report.py
~~~

- 编译前校验两个输入源文件的散列。实验分支默认关闭。仅在子进程中设置 A770_LAB_STAGE16 启用，不能把它用于官方排行榜。A770_LAB_TRACE 只在需要确认选路时设置。
- 本机 MSVC 19.42 处理原代码中的三处条件表达式时将数组引用衰减为指针，报 C2664。实验脚本在两组都使用相同的“先选地址、再解引用”写法，保留数组类型。没有改动独立运行的官方二进制。
- Vulkan 和 CPU 比对使用项目的 test-backend-ops 原始误差判据。在 backend 测试里显式加载 Khronos 验证层，计时测试不加载。实验日志文件仅摘录与路径选择、计时和检查结果有关的内容，移除了本机路径。程序与模型不上传。
- 本机编译会用 CMake 获取 b13633 固定的 shaderc 和依赖。若网络或源文件摘要有变化，请核对上游版本。不要混用其他版本生成的文件。
