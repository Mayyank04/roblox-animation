$ErrorActionPreference = "Stop"
Write-Host "Installing Born in Lore Python dependencies..." -ForegroundColor Cyan
python -m pip install -r (Join-Path $PSScriptRoot "requirements.txt")
Write-Host "Installing Playwright Chromium..." -ForegroundColor Cyan
python -m playwright install chromium
if (Get-Command ffmpeg -ErrorAction SilentlyContinue) {
    Write-Host "FFmpeg detected:" (ffmpeg -version | Select-Object -First 1) -ForegroundColor Green
} else {
    Write-Warning "FFmpeg not found on PATH. Install with: winget install Gyan.FFmpeg"
}
Write-Host "Born in Lore setup complete!" -ForegroundColor Green
