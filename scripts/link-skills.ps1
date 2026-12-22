<#
.SYNOPSIS
将仓库中的所有主用 TA 技能以目录联接（Junction，无需管理员权限）方式链接到本地 Agent 技能目录：
  - ~/.claude/skills (Claude Code)
  - ~/.agents/skills (Codex / Cursor / Agent Skills 兼容端)
拉取或修改本仓库 dev 分支后，所有已安装的技能即时生效。
#>
$ErrorActionPreference = "Stop"

$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$Dests = @(
    (Join-Path $HOME ".claude\skills"),
    (Join-Path $HOME ".agents\skills")
)

$SkillFiles = Get-ChildItem -Path (Join-Path $RepoRoot "skills") -Recurse -Filter "SKILL.md" | Where-Object {
    $_.FullName -notmatch "[\\/]node_modules[\\/]" -and
    $_.FullName -notmatch "[\\/]deprecated[\\/]" -and
    $_.FullName -notmatch "[\\/]misc[\\/]"
}

foreach ($Dest in $Dests) {
    if (-not (Test-Path $Dest)) {
        New-Item -ItemType Directory -Path $Dest -Force | Out-Null
    }

    foreach ($File in $SkillFiles) {
        $SrcDir = $File.Directory.FullName
        $Name = $File.Directory.Name
        $Target = Join-Path $Dest $Name

        if (Test-Path $Target) {
            $Item = Get-Item $Target -Force
            if ($Item.Attributes -band [IO.FileAttributes]::ReparsePoint) {
                $Item.Delete()
            } else {
                Remove-Item -Path $Target -Recurse -Force
            }
        }

        New-Item -ItemType Junction -Path $Target -Target $SrcDir | Out-Null
        Write-Host "linked $Name -> $SrcDir ($Dest)"
    }
}
Write-Host "`nDone! TA skills linked into local agent directories." -ForegroundColor Green
