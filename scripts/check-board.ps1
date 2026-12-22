# 使用固定的上游快照，独立检查标准台账
. "$PSScriptRoot\dev.ps1"
Push-Location $src
try {
    $env:AWS_LC_SYS_PREBUILT_NASM='1'
    cargo.exe build --locked -j 4
    if ($LASTEXITCODE) { throw 'vk-evolve 编译失败' }
} finally { Pop-Location }
python.exe scripts/leaderboard.py
if ($LASTEXITCODE) { throw '排行榜校验失败' }
