# FFmpeg Installation Helper Script
Write-Host "FFmpeg Installation Helper" -ForegroundColor Green
Write-Host "=========================" -ForegroundColor Green

Write-Host "`nStep 1: Download FFmpeg" -ForegroundColor Yellow
Write-Host "Please download FFmpeg from: https://github.com/BtbN/FFmpeg-Builds/releases" -ForegroundColor Cyan
Write-Host "Download the latest 'ffmpeg-master-latest-win64-gpl.zip' file" -ForegroundColor Cyan

Write-Host "`nStep 2: Extract and Setup" -ForegroundColor Yellow
Write-Host "1. Extract the downloaded zip file" -ForegroundColor Cyan
Write-Host "2. Copy the extracted folder to C:\ffmpeg" -ForegroundColor Cyan
Write-Host "3. Make sure C:\ffmpeg\bin contains ffmpeg.exe" -ForegroundColor Cyan

Write-Host "`nStep 3: Add to PATH" -ForegroundColor Yellow
$ffmpegPath = "C:\ffmpeg\bin"

if (Test-Path $ffmpegPath) {
    Write-Host "FFmpeg found at $ffmpegPath" -ForegroundColor Green
    
    # Check if already in PATH
    $currentPath = [Environment]::GetEnvironmentVariable("PATH", "User")
    if ($currentPath -like "*$ffmpegPath*") {
        Write-Host "FFmpeg is already in your PATH!" -ForegroundColor Green
    } else {
        Write-Host "Adding FFmpeg to PATH..." -ForegroundColor Yellow
        $newPath = "$currentPath;$ffmpegPath"
        [Environment]::SetEnvironmentVariable("PATH", $newPath, "User")
        Write-Host "FFmpeg added to PATH successfully!" -ForegroundColor Green
        Write-Host "Please restart your terminal/PowerShell for changes to take effect." -ForegroundColor Yellow
    }
} else {
    Write-Host "FFmpeg not found at $ffmpegPath" -ForegroundColor Red
    Write-Host "Please complete steps 1 and 2 first." -ForegroundColor Red
}

Write-Host "`nStep 4: Verify Installation" -ForegroundColor Yellow
Write-Host "After restarting your terminal, run: ffmpeg -version" -ForegroundColor Cyan 