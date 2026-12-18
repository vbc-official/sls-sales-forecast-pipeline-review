<#
.SYNOPSIS
PowerShell runner for standalone skill repository sls-sales-forecast-pipeline-review.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/sls-sales-forecast-pipeline-review'
)

$ErrorActionPreference = 'Stop'
$SkillId = '188'
$SkillSlug = 'sls-sales-forecast-pipeline-review'
$RepoUrl = 'https://github.com/vbc-official/sls-sales-forecast-pipeline-review.git'

$RequiredInputs = @(
    @{ Field = 'Chỉ tiêu doanh số kỳ (Quota)'; Detail = 'Mục tiêu doanh thu tháng/quý của từng cá nhân và toàn đội, trừ đi phần đã thực thu/đã ký.' },
    @{ Field = 'Dữ liệu Pipeline hiện tại trên CRM'; Detail = 'Danh sách toàn bộ Deal đang mở, giá trị, giai đoạn, ngày dự kiến chốt và ngày cập nhật gần nhất.' },
    @{ Field = 'Tỷ lệ thắng lịch sử (Historical Win Rate)'; Detail = 'Tỷ lệ chuyển đổi thực tế từ từng giai đoạn Pipeline trong 2-4 quý gần nhất.' },
    @{ Field = 'Chu kỳ bán hàng trung bình'; Detail = 'Số ngày trung bình từ lúc mở Deal đến lúc Closed-Won để đánh giá tính khả thi của ngày chốt dự kiến.' }
)
$Checklist = @(
    'Mẫu bảng Dashboard Dự báo doanh số theo 4 nhóm (Closed, Commit, Best Case, Pipeline).',
    'Chương trình họp Pipeline Review 45 phút hàng tuần (Agenda & Deal Inspection Questions).',
    'Bộ quy tắc vệ sinh Pipeline (Pipeline Hygiene Checklist) trước mỗi buổi họp.',
    'Bảng theo dõi Độ chính xác dự báo (Forecast Accuracy) theo từng tháng/quý.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Họp rà soát Pipeline và dự báo doanh số bán hàng chính xác'
            Category = 'Bán hàng B2B/B2C, CRM & Chăm sóc Khách hàng'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
