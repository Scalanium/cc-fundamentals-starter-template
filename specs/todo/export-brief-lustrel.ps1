# ============================================================
# MIDI. - Export brief Lustrel en .docx style Stripe Press
# ============================================================
# Usage :
#   1. Installer pandoc : winget install --id JohnMacFarlane.Pandoc
#   2. Depuis la racine du repo :
#      pwsh -File specs/todo/export-brief-lustrel.ps1
#
# Sortie : specs/todo/brief-lustrel-2026-05-19.docx
# ============================================================

$ErrorActionPreference = "Stop"

$repoRoot   = (Resolve-Path "$PSScriptRoot\..\..").Path
$inputMd    = Join-Path $repoRoot "specs\todo\brief-lustrel-2026-05-19.md"
$outputDocx = Join-Path $repoRoot "specs\todo\brief-lustrel-2026-05-19.docx"
$styleRef   = Join-Path $repoRoot "specs\todo\stripe-style-reference.docx"

# Verifier pandoc
$pandoc = Get-Command pandoc -ErrorAction SilentlyContinue
if (-not $pandoc) {
    Write-Host ""
    Write-Host "Pandoc introuvable. Installation :" -ForegroundColor Yellow
    Write-Host "  winget install --id JohnMacFarlane.Pandoc" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Ou : https://pandoc.org/installing.html"
    exit 1
}

Write-Host "Pandoc detecte : $($pandoc.Source)" -ForegroundColor Green

# Generer un reference docx Stripe-style si absent
if (-not (Test-Path $styleRef)) {
    Write-Host "Generation reference docx Stripe-style..." -ForegroundColor Yellow
    pandoc -o $styleRef --print-default-data-file reference.docx 2>$null
    if (-not (Test-Path $styleRef)) {
        # Fallback : extraire la reference standard
        pandoc --print-default-data-file=reference.docx | Out-Null
        pandoc -o $styleRef /dev/null 2>$null
    }
}

# Conversion pandoc
# Style "Stripe Press" approche :
#   - police Inter (fallback Helvetica Neue / system sans)
#   - marges genereuses
#   - titre de niveau 1 grand et leger
#   - corps regulier 11pt
#   - palette : noir + un accent gris graphite
$pandocArgs = @(
    $inputMd
    "-o", $outputDocx
    "--from", "markdown+yaml_metadata_block+pipe_tables+smart"
    "--to", "docx"
    "--standalone"
    "--toc"
    "--toc-depth=2"
    "-V", "lang=fr"
    "--metadata", "title=MIDI. x Lustrel Laboratoires"
    "--metadata", "subtitle=Brief de formulation - Gamme V1 (5 SKU)"
)

if (Test-Path $styleRef) {
    $pandocArgs += @("--reference-doc", $styleRef)
}

Write-Host "Conversion en cours..." -ForegroundColor Cyan
& pandoc @pandocArgs

if (Test-Path $outputDocx) {
    $size = (Get-Item $outputDocx).Length / 1KB
    Write-Host ""
    Write-Host "OK : $outputDocx" -ForegroundColor Green
    Write-Host ("     taille : {0:N1} KB" -f $size)
    Write-Host ""
    Write-Host "Prochaine etape : ouvrir le .docx dans Word,"
    Write-Host "  - basculer la police en Inter (ou Helvetica Neue)"
    Write-Host "  - verifier la hierarchie des titres"
    Write-Host "  - exporter en PDF pour piece jointe email Lustrel"
} else {
    Write-Host "Echec de la conversion." -ForegroundColor Red
    exit 1
}
