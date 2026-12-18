<#
.SYNOPSIS
PowerShell runner for standalone skill repository ads-click-fraud-bot-mitigation.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ads-click-fraud-bot-mitigation'
)

$ErrorActionPreference = 'Stop'
$SkillId = '146'
$SkillSlug = 'ads-click-fraud-bot-mitigation'
$RepoUrl = 'https://github.com/vbc-official/ads-click-fraud-bot-mitigation.git'

$RequiredInputs = @(
    @{ Field = 'Dữ liệu chiến dịch bị nghi ngờ'; Detail = 'Báo cáo theo giờ/ngày (Clicks, Invalid Clicks, Impressions, CTR, Bounce Rate, Avg. Engagement Time).' },
    @{ Field = 'Báo cáo Placement / Where Ads Showed'; Detail = 'Danh sách website, kênh YouTube, ứng dụng mobile đang ngốn ngân sách hiển thị.' },
    @{ Field = 'Nền tảng & Công cụ theo dõi'; Detail = 'Google Ads, Meta Ads, TikTok Ads, GA4, Microsoft Clarity hoặc phần mềm chống click ảo chuyên dụng (ClickCease, CHEQ).' },
    @{ Field = 'Phạm vi địa lý & Thiết bị'; Detail = 'Khu vực mục tiêu thực tế và tỷ lệ traffic theo thiết bị (Mobile App vs Mobile Web vs Desktop).' }
)
$Checklist = @(
    'Checklist rà soát và loại trừ vị trí hiển thị rác cho Google Ads (GDN/Search/PMax), Meta Ads và TikTok Ads.',
    'Quy trình phát hiện IP/Traffic bất thường qua Google Ads + GA4 + Clarity.',
    'Bộ cấu hình bảo vệ Form thu Lead (reCAPTCHA, câu hỏi lọc, chuyển đổi mục tiêu Bidding).',
    'Mẫu hồ sơ thu thập bằng chứng gửi Google Ads Click Quality Investigation khi cần.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Phòng chống click ảo và lọc vị trí hiển thị kém chất lượng'
            Category = 'Quảng cáo Trả phí Đa kênh (Paid Ads & Growth)'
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
