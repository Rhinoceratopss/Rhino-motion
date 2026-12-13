# Rhino Motion - instalação no Windows (PowerShell)
# Uso: clique com o botão direito > "Executar com o PowerShell", ou:  powershell -ExecutionPolicy Bypass -File setup.ps1
$ErrorActionPreference = "Stop"
function Tem($cmd) { [bool](Get-Command $cmd -ErrorAction SilentlyContinue) }
function Instala($id, $nome) {
  if (-not (Tem winget)) { Write-Host "Instale $nome manualmente e rode este script de novo." -ForegroundColor Yellow; exit 1 }
  Write-Host "Instalando $nome..." -ForegroundColor Cyan
  winget install --id $id -e --accept-source-agreements --accept-package-agreements
}
if (-not (Tem node))   { Instala "OpenJS.NodeJS.LTS" "Node.js" }
if (-not (Tem python)) { Instala "Python.Python.3.12" "Python" }
if (-not (Tem ffmpeg)) { Instala "Gyan.FFmpeg" "ffmpeg" }
$env:Path = [Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [Environment]::GetEnvironmentVariable("Path","User")

Write-Host "Pacotes Python..." -ForegroundColor Cyan
python -m pip install --upgrade pip
python -m pip install opencv-python numpy scipy librosa soundfile

Write-Host "Navegador do Playwright (Chromium)..." -ForegroundColor Cyan
npx -y playwright install chromium

$destinos = @(Join-Path $env:USERPROFILE ".claude\skills")
$alt = Join-Path $env:USERPROFILE ".agents\skills"
if (Test-Path $alt) { $destinos += $alt }
foreach ($d in $destinos) {
  Write-Host "Copiando a skill para $d\motion-video ..." -ForegroundColor Cyan
  New-Item -ItemType Directory -Force -Path $d | Out-Null
  Copy-Item -Recurse -Force (Join-Path $PSScriptRoot "motion-video") $d
}

Write-Host ""
Write-Host "Pronto. Abra um chat novo no Claude Code e peça um vídeo." -ForegroundColor Green
node --version; python --version; ffmpeg -version | Select-Object -First 1
