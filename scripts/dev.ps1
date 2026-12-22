# 加载 VS 编译环境到当前 PowerShell 进程，不修改用户或系统配置
$ErrorActionPreference='Stop'
$root=Split-Path $PSScriptRoot -Parent
Set-Location $root
$vswhere=Join-Path ${env:ProgramFiles(x86)} 'Microsoft Visual Studio\Installer\vswhere.exe'
$vs=& $vswhere -latest -products '*' -requires Microsoft.VisualStudio.Component.VC.Tools.x86.x64 -property installationPath
if (-not $vs) { throw '需要 Visual Studio 的 C++ x64 编译工具' }
Import-Module "$vs\Common7\Tools\Microsoft.VisualStudio.DevShell.dll"
Enter-VsDevShell -VsInstallPath $vs -SkipAutomaticLocation -DevCmdArguments '-arch=x64 -host_arch=x64' | Out-Null
if (Test-Path "$root\runtimes\sdk\Include\vulkan\vulkan.h") { $env:VULKAN_SDK="$root\runtimes\sdk" }
if (-not $env:VULKAN_SDK -and $MyInvocation.ScriptName -notlike '*check-board.ps1') { throw '需要 Vulkan SDK 或实验目录下的便携 SDK' }
if ($env:VULKAN_SDK) { $env:VK_LAYER_PATH="$env:VULKAN_SDK\Bin" }
if ($env:VULKAN_SDK) { $env:PATH="$env:VULKAN_SDK\Bin;$env:PATH" }
$env:PATH="$vs\Common7\IDE\CommonExtensions\Microsoft\CMake\CMake\bin;$env:PATH"
$env:OMP_NUM_THREADS='6'
$src=(Get-Item work/vk-evolve-*).FullName
$inc="$root\work\llama.cpp-b13633\ggml\src\ggml-vulkan\vulkan-shaders"
