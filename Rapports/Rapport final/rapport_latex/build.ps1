# Compilation automation script for LaTeX report
param(
    [switch]$Clean,
    [switch]$Watch
)

if ($Clean) {
    Write-Host "Cleaning LaTeX auxiliary files..." -ForegroundColor Cyan
    Remove-Item -Force -ErrorAction SilentlyContinue *.aux, *.bbl, *.blg, *.fdb_latexmk, *.fls, *.lof, *.lot, *.log, *.out, *.toc, *.synctex.gz
    Write-Host "Cleaned successfully." -ForegroundColor Green
    exit 0
}

Write-Host "Compiling main.tex (Pass 1: PDFLaTeX)..." -ForegroundColor Cyan
pdflatex -synctex=1 -interaction=nonstopmode main.tex

if ($LASTEXITCODE -eq 0) {
    Write-Host "Compiling main.tex (Pass 2: References & TOC sync)..." -ForegroundColor Cyan
    pdflatex -synctex=1 -interaction=nonstopmode main.tex
    Write-Host "Build complete! Output: main.pdf" -ForegroundColor Green
} else {
    Write-Host "Compilation encountered warnings or errors. Check main.log." -ForegroundColor Yellow
}
