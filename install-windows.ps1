<#
.SYNOPSIS
    Tauon Music Box v15.2.0 için %100 Türkçe dil paketini kurar.
.DESCRIPTION
    Mevcut tauon.mo dosyasını tauon.mo.bak olarak yedekler (daha önce yedeklenmediyse)
    ve yalnızca locale\tr\LC_MESSAGES\tauon.po ile tauon.mo dosyalarını kopyalar.
    Hiçbir kod (.py, .exe, .dll) veya yapılandırma (tauon.conf) dosyasına dokunmaz.
.PARAMETER TauonPath
    Tauon Music Box kurulum klasörünün yolu. Boş bırakılırsa yaygın konumlar taranır.
#>
param(
    [string]$TauonPath = ""
)

$ErrorActionPreference = "Stop"

$scriptRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$srcPo = Join-Path $scriptRoot "locale\tr\LC_MESSAGES\tauon.po"
$srcMo = Join-Path $scriptRoot "locale\tr\LC_MESSAGES\tauon.mo"

if (-not (Test-Path $srcMo)) {
    throw "Kaynak dil dosyası bulunamadı: $srcMo"
}

if ([string]::IsNullOrWhiteSpace($TauonPath)) {
    $candidates = @(
        (Join-Path $env:ProgramFiles "TauonMusicBox"),
        (Join-Path ${env:ProgramFiles(x86)} "TauonMusicBox"),
        (Join-Path $env:LOCALAPPDATA "Programs\TauonMusicBox"),
        (Join-Path $env:LOCALAPPDATA "TauonMusicBox"),
        (Get-Location).Path
    ) | Where-Object { $_ -and (Test-Path (Join-Path $_ "_internal\python\site-packages\tauon\locale")) }

    if ($candidates.Count -gt 0) {
        $TauonPath = $candidates[0]
        Write-Host "Tauon Music Box klasörü bulundu: $TauonPath" -ForegroundColor Cyan
    } else {
        $TauonPath = Read-Host "Tauon Music Box kurulum klasörünün tam yolunu girin"
    }
}

$localeRoot = Join-Path $TauonPath "_internal\python\site-packages\tauon\locale"
if (-not (Test-Path $localeRoot)) {
    throw "Geçerli bir Tauon Music Box klasörü değil (locale dizini bulunamadı): $localeRoot"
}

$targetDir = Join-Path $localeRoot "tr\LC_MESSAGES"
New-Item -ItemType Directory -Path $targetDir -Force | Out-Null

$targetMo = Join-Path $targetDir "tauon.mo"
$backupMo = Join-Path $targetDir "tauon.mo.bak"
if ((Test-Path $targetMo) -and -not (Test-Path $backupMo)) {
    Copy-Item -Path $targetMo -Destination $backupMo -Force
    Write-Host "Orijinal tauon.mo yedeklendi: $backupMo" -ForegroundColor Yellow
}

Copy-Item -Path $srcMo -Destination $targetMo -Force
if (Test-Path $srcPo) {
    Copy-Item -Path $srcPo -Destination (Join-Path $targetDir "tauon.po") -Force
}

Write-Host ""
Write-Host "Kurulum tamamlandı! (%100 Türkçe dil paketi kopyalandı)" -ForegroundColor Green
Write-Host "Hedef klasör: $targetDir"
Write-Host "Tauon Music Box açıksa kapatıp yeniden başlatmanız yeterlidir."
Write-Host "Sistem diliniz Türkçe değilse tauon.conf içinde display-language = `"tr`" ayarlayın."