param(
    [string]$Src = "D:\PROJECTS\LiteratureSearcher\候选算法\03_LLaDA",
    [string]$Work = "D:\PROJECTS\MoMoJeeObsidian\MoMoJeeOsidian\机器学习初步\作业\LLaDA扩散语言模型综述\data\mineru",
    [int]$Limit = 0
)

$ErrorActionPreference = "Continue"
New-Item -ItemType Directory -Path $Work -Force | Out-Null
$inp = Join-Path $Work "_input.txt"
1..12 | ForEach-Object { "" } | Set-Content -LiteralPath $inp -Encoding ASCII

$progress = Join-Path $Work "progress.txt"
$pdfs = Get-ChildItem -LiteralPath $Src -Recurse -Filter *.pdf | Sort-Object FullName
if ($Limit -gt 0) { $pdfs = $pdfs | Select-Object -First $Limit }

$hashes = @{}
$done = 0
$skip = 0
$fail = 0
$index = 0

foreach ($pdf in $pdfs) {
    $index++
    $hash = (Get-FileHash -LiteralPath $pdf.FullName -Algorithm MD5).Hash
    if ($hashes.ContainsKey($hash)) {
        Add-Content -LiteralPath $progress -Value "$(Get-Date -Format s)`tSKIP_DUP`t$($pdf.Name)" -Encoding UTF8
        $skip++
        continue
    }
    $hashes[$hash] = $true

    $slug = [IO.Path]::GetFileNameWithoutExtension($pdf.Name)
    $slug = ($slug -replace '[^\w\-\.]', '_')
    if ($slug.Length -gt 90) { $slug = $slug.Substring(0, 90) }
    $dir = Join-Path $Work $slug
    $md = Join-Path $dir ([IO.Path]::GetFileNameWithoutExtension($pdf.Name) + ".md")

    if (Test-Path -LiteralPath $md) {
        Add-Content -LiteralPath $progress -Value "$(Get-Date -Format s)`tSKIP_DONE`t$($pdf.Name)" -Encoding UTF8
        $skip++
        continue
    }

    New-Item -ItemType Directory -Path $dir -Force | Out-Null
    $dest = Join-Path $dir $pdf.Name
    if (-not (Test-Path -LiteralPath $dest)) {
        try { New-Item -ItemType HardLink -Path $dest -Target $pdf.FullName -ErrorAction Stop | Out-Null }
        catch { Copy-Item -LiteralPath $pdf.FullName -Destination $dest -Force }
    }

    $log = Join-Path $dir "log.txt"
    $start = Get-Date
    $ok = $false
    for ($attempt = 1; $attempt -le 2; $attempt++) {
        Start-Process -FilePath "cmd.exe" -ArgumentList "/c","mineru-downloader `"$dir`" --cli --language en --batch-size 1 --poll-interval 5 < `"$inp`" > `"$log`" 2>&1" -WindowStyle Hidden -Wait
        if (Test-Path -LiteralPath $md) { $ok = $true; break }
        $text = if (Test-Path -LiteralPath $log) { Get-Content -LiteralPath $log -Raw -Encoding UTF8 } else { "" }
        if ($text -match "429|额度|limit") { Start-Sleep -Seconds 120 } else { Start-Sleep -Seconds 15 }
    }

    $sec = [int]((Get-Date) - $start).TotalSeconds
    if ($ok) {
        Add-Content -LiteralPath $progress -Value "$(Get-Date -Format s)`tOK`t$($pdf.Name)`t${sec}s" -Encoding UTF8
        $done++
    } else {
        Add-Content -LiteralPath $progress -Value "$(Get-Date -Format s)`tFAIL`t$($pdf.Name)`t${sec}s" -Encoding UTF8
        $fail++
    }
}

Add-Content -LiteralPath $progress -Value "$(Get-Date -Format s)`tSUMMARY`tindex=$index done=$done fail=$fail skip=$skip" -Encoding UTF8

