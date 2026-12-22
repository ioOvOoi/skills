<#
.SYNOPSIS
维护者自用的 dev-only 脚本：将本仓库主用 TA 技能以目录联接（Junction，无需管理员权限）方式链接到本地 Agent 技能目录。
  默认目标：
  - ~/.claude/skills (Claude Code)
  - ~/.agents/skills (Codex / Cursor / Agent Skills 兼容端)
  可选开关：
  - -IncludeAgy：额外链接到 ~/.gemini/config/skills
  - -IncludePi：额外链接到 ~/.pi/agent/skills
  - -Force：目标已存在且为真实目录时先备份为 .bak-<时间戳> 再创建联接；目标是指向仓库外部的联接时允许替换。

.NOTES
WARNING: 若本机已使用 Magpie Library 等外部技能管理器托管技能，请勿直接运行此脚本覆盖同名上游技能，避免语义分裂。
本脚本仅为维护者本地调试 dev 分支使用，不是面向普通用户的官方安装器。
#>
[CmdletBinding()]
param(
    [switch]$Force,
    [switch]$IncludeAgy,
    [switch]$IncludePi
)

$ErrorActionPreference = "Stop"

function Test-PathInsideRoot {
    param(
        [Parameter(Mandatory = $true)][string]$Candidate,
        [Parameter(Mandatory = $true)][string]$Root
    )
    $NormRoot = [System.IO.Path]::GetFullPath($Root).TrimEnd('\', '/')
    $NormCandidate = [System.IO.Path]::GetFullPath($Candidate).TrimEnd('\', '/')
    if ($NormCandidate.Equals($NormRoot, [System.StringComparison]::OrdinalIgnoreCase)) {
        return $true
    }
    $RootPrefix = $NormRoot + [System.IO.Path]::DirectorySeparatorChar
    return $NormCandidate.StartsWith($RootPrefix, [System.StringComparison]::OrdinalIgnoreCase)
}

function Resolve-LinkTarget {
    param([Parameter(Mandatory = $true)][System.IO.FileSystemInfo]$Item)
    $RawTarget = @($Item.Target) | Where-Object { -not [string]::IsNullOrWhiteSpace($_) } | Select-Object -First 1
    if (-not $RawTarget) {
        return $null
    }
    # 剥离 Windows 联接/符号链接常见的 \\?\ 或 \??\ 设备前缀，避免 Path.GetFullPath 报格式错误
    $CleanTarget = $RawTarget -replace '^(\\\\\?\\|\\\?\?\\)', ''
    if (-not [System.IO.Path]::IsPathRooted($CleanTarget)) {
        $ParentDir = Split-Path -Path $Item.FullName -Parent
        $CleanTarget = Join-Path $ParentDir $CleanTarget
    }
    return [System.IO.Path]::GetFullPath($CleanTarget)
}

$RepoRoot = [System.IO.Path]::GetFullPath((Resolve-Path (Join-Path $PSScriptRoot "..")).Path).TrimEnd('\', '/')
$Dests = @(
    (Join-Path $HOME ".claude\skills"),
    (Join-Path $HOME ".agents\skills")
)
if ($IncludeAgy) {
    $Dests += (Join-Path $HOME ".gemini\config\skills")
}
if ($IncludePi) {
    $Dests += (Join-Path $HOME ".pi\agent\skills")
}

Write-Warning "dev-only script: 若本机已使用 Magpie Library 等外部技能管理器，请勿直接运行此脚本覆盖同名上游技能，避免语义分裂。"

# deprecated/ 与 misc/ 不属于日常主用集合，与 link-skills.sh 保持一致
$SkillFiles = Get-ChildItem -Path (Join-Path $RepoRoot "skills") -Recurse -Filter "SKILL.md" | Where-Object {
    $_.FullName -notmatch "[\\/]node_modules[\\/]" -and
    $_.FullName -notmatch "[\\/]deprecated[\\/]" -and
    $_.FullName -notmatch "[\\/]misc[\\/]"
}

$LinkedCount = 0
$SkippedCount = 0

foreach ($Dest in $Dests) {
    # 循环联接防护：若 $Dest 自身是指向本仓库内部的联接/符号链接，立即中止避免污染工作区
    $DestItem = Get-Item -LiteralPath $Dest -Force -ErrorAction SilentlyContinue
    if ($DestItem -and ($DestItem.Attributes -band [IO.FileAttributes]::ReparsePoint)) {
        $DestResolved = Resolve-LinkTarget -Item $DestItem
        if ($DestResolved -and (Test-PathInsideRoot -Candidate $DestResolved -Root $RepoRoot)) {
            throw "error: $Dest is a reparse point into this repo ($DestResolved). Remove it and re-run; the script will recreate it as a real dir."
        }
    }

    if (-not (Test-Path -LiteralPath $Dest)) {
        New-Item -ItemType Directory -Path $Dest -Force | Out-Null
    }

    foreach ($File in $SkillFiles) {
        $SrcDir = $File.Directory.FullName
        $Name = $File.Directory.Name
        $Target = Join-Path $Dest $Name

        $Item = Get-Item -LiteralPath $Target -Force -ErrorAction SilentlyContinue
        if ($Item) {
            if ($Item.Attributes -band [IO.FileAttributes]::ReparsePoint) {
                $ExistingTarget = Resolve-LinkTarget -Item $Item
                $PointsIntoRepo = $ExistingTarget -and (Test-PathInsideRoot -Candidate $ExistingTarget -Root $RepoRoot)
                if (-not $PointsIntoRepo) {
                    if (-not $Force) {
                        Write-Warning "SKIP (external reparse point): $Target -> '$ExistingTarget'. Pass -Force to replace."
                        $SkippedCount++
                        continue
                    }
                    Write-Warning "FORCE replacing external reparse point: $Target -> '$ExistingTarget'"
                }
                $Item.Delete()
            } else {
                if (-not $Force) {
                    Write-Warning "SKIP (existing non-link): $Target. Pass -Force to back up and link."
                    $SkippedCount++
                    continue
                }
                $Backup = "$Target.bak-$(Get-Date -Format 'yyyyMMddHHmmss')"
                Move-Item -LiteralPath $Target -Destination $Backup
                Write-Host "backed up $Target -> $Backup" -ForegroundColor Yellow
            }
        }

        New-Item -ItemType Junction -Path $Target -Target $SrcDir | Out-Null
        Write-Host "linked $Name -> $SrcDir ($Dest)"
        $LinkedCount++
    }
}

Write-Host "`nDone! Linked: $LinkedCount, Skipped: $SkippedCount." -ForegroundColor Green
