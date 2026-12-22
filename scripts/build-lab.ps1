# 本项目的 A/B 实验编译。只使用实验目录里的独立源代码，不改用户的运行时
. "$PSScriptRoot\dev.ps1"
$env:CMAKE_BUILD_PARALLEL_LEVEL='5'
$env:CL='/utf-8'
$env:NINJA_STATUS='[%f/%t %e] '
cmake.exe -S work/llama.cpp-b13633 -B work/b -G Ninja -DCMAKE_BUILD_TYPE=Release -DGGML_VULKAN=ON -DLLAMA_BUILD_SERVER=OFF -DLLAMA_BUILD_APP=OFF -DLLAMA_BUILD_EXAMPLES=OFF -DLLAMA_BUILD_TESTS=ON -DLLAMA_BUILD_TOOLS=ON -DLLAMA_OPENSSL=OFF -DGGML_NATIVE=ON -DGGML_BACKEND_DL=OFF -DLLAMA_BUILD_UI=OFF -DGGML_CCACHE=OFF -DGGML_RPC=OFF -DLLAMA_BUILD_NUMBER=13633 -DLLAMA_BUILD_COMMIT=e251ff1fd-lab
if ($LASTEXITCODE) { throw '配置失败' }
cmake.exe --build work/b -j 5 --target ggml-vulkan-shaderc-build
if ($LASTEXITCODE) { throw '着色器编译器构建失败' }
cmake.exe --build work/b -j 5 --target llama-bench llama-perplexity test-backend-ops
if ($LASTEXITCODE) { throw '编译失败' }
