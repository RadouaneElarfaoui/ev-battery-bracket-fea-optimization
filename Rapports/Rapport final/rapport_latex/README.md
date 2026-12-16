# Étude, Dimensionnement et Optimisation d'un Support de Batterie de Véhicule Électrique

**Author(s):** Farid El Abisisi, Radouane Elarfaoui, Arkhis M'hammed  
**Supervisor:** Fatima Ezzahra Fekak  
**Institution:** ENSA Fès -- USMBA  
**Host Organization:** Host Company / Industrial Partner  
**Academic Year:** 2026 -- 2027  

## Project Structure
- `main.tex`: Master LaTeX document configuring `styles.sty`, metadata, and chapter structure.
- `styles.sty`: Page geometry, ENSAF Blue color palette, `fancyhdr` headers/footers, typography, and caption setup.
- `customboxes.sty`: 9 custom visual containers (`eqbox`, `remarque`, `hypothese`, `definition`, `resultat`, `conclusioninter`, `premiumtable`, `kpibox`, `imgframe`).
- `cover_page.tex`: Framed TikZ title page with `images/logo_ensaf.png`.
- `chapters/`: Modular chapter files (`00_frontmatter.tex` through `04_conclusion.tex`).
- `figures/` & `images/`: Project figures, CAD diagrams, and institutional logos (`images/logo_ensaf.png`).
- `build.ps1`: Quick two-pass PowerShell compilation script.
- `GEMINI.md`: LaTeX coding, non-drifting float rules, and table alignment rules for AI assistants.

## Compilation
Using PowerShell:
```powershell
.\build.ps1
```
Or directly:
```bash
pdflatex -synctex=1 -interaction=nonstopmode main.tex
pdflatex -synctex=1 -interaction=nonstopmode main.tex
```
