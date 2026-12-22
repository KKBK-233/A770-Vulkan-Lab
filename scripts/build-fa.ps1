# 使用项目的原始 CPU 对照程序，保留 Vulkan 验证层，按显卡能力编译通用 FMA 路径
. "$PSScriptRoot\dev.ps1"
cl.exe /nologo /std:c++20 /O2 /arch:AVX2 /EHsc /openmp /I"$env:VULKAN_SDK\Include" "$src\harnesses\flash_attn\fa_bench.cpp" /Fowork\fa.obj /Fework\fa.exe /link "$env:VULKAN_SDK\Lib\vulkan-1.lib"
if ($LASTEXITCODE) { throw '编译验证器失败' }
glslc.exe -fshader-stage=compute --target-env=vulkan1.2 -I "$inc" -DFLOAT_TYPE=float16_t -DFLOAT_TYPEV2=f16vec2 -DFLOAT_TYPEV4=f16vec4 -DFLOAT16=1 '-DFLOAT_TYPE_MAX=float16_t(65504.0)' -DACC_TYPE=float -DACC_TYPEV2=vec2 -DACC_TYPEV4=vec4 -DDATA_A_IQ4_NL=1 -DQ_TYPE=float -DD_TYPE=float -DD_TYPEV4=vec4 "$inc\flash_attn.comp" -o work/fa.spv
if ($LASTEXITCODE) { throw '着色器编译失败' }
spirv-val.exe --target-env vulkan1.2 work/fa.spv
if ($LASTEXITCODE) { throw '着色器验证失败' }
