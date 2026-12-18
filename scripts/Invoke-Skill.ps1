<#
.SYNOPSIS
PowerShell runner for standalone skill repository fnb-prime-cost-labor-scheduling.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/fnb-prime-cost-labor-scheduling'
)

$ErrorActionPreference = 'Stop'
$SkillId = '306'
$SkillSlug = 'fnb-prime-cost-labor-scheduling'
$RepoUrl = 'https://github.com/vbc-official/fnb-prime-cost-labor-scheduling.git'

$RequiredInputs = @(
    @{ Field = 'Báo cáo doanh thu theo giờ'; Detail = 'Dữ liệu doanh thu và số hóa đơn theo từng khung giờ trong ngày (Hourly Sales Report) của 4 tuần gần nhất.' },
    @{ Field = 'Tổng quỹ lương & phụ cấp'; Detail = 'Lương cứng Full-time, lương giờ Part-time, phụ cấp ăn ca, thưởng doanh số, BHXH và chi phí tăng ca.' },
    @{ Field = 'Định mức giá vốn (COGS %)'; Detail = 'Tỷ lệ giá vốn nguyên liệu thực tế của quán trong tháng gần nhất.' },
    @{ Field = 'Cơ cấu vị trí vận hành'; Detail = 'Số lượng vị trí tối thiểu để mở cửa/đóng cửa (Bếp, Bar, Phục vụ, Thu ngân) và thời gian chuẩn bị đầu/cuối ca.' }
)
$Checklist = @(
    'Bảng tính theo dõi Prime Cost theo tuần và tháng (tách rõ COGS % và Labor %).',
    'Biểu đồ doanh thu theo giờ (Hourly Sales vs Labor Hours) cho ngày thường và cuối tuần.',
    'Mẫu bảng xếp ca thông minh (Smart Roster Template) kết hợp ca Full-time và Part-time.',
    'Quy định kiểm soát tăng ca (OT Policy) và kế hoạch đào tạo chéo nhân sự.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Kiểm soát Prime Cost (COGS + Nhân sự) và xếp ca linh hoạt theo giờ cao điểm'
            Category = 'F&B, Nhà hàng, Khách sạn & Du lịch'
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
