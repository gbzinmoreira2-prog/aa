$ErrorActionPreference = 'Stop'
$resolveBase = Join-Path $env:APPDATA 'Blackmagic Design\DaVinci Resolve\Fusion\Scripts\Utility'
$target = Join-Path $resolveBase 'AA Reference Color'
New-Item -ItemType Directory -Force -Path $target | Out-Null
$source = Join-Path $PSScriptRoot 'Scripts\Utility'
Copy-Item -Path (Join-Path $source '*') -Destination $target -Recurse -Force
Write-Host "AA Reference Color instalado em: $target"
Write-Host "Abra o DaVinci Resolve e use Workspace > Scripts > Utility > AA Reference Color."
