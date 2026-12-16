# LaTeX Coding, Amendment & Anti-Drift Rules for Gemini

## 1. Strict Float Placement & Source-Order Synchronization (Figures & Tables)
- **Source-Order Invariance (Zero Float Drifting):** Floats (`figure`, `table`) MUST appear in the rendered document in the exact sequential order and location they appear in the LaTeX source code. Floats must never jump across sections, leapfrog adjacent text, or defer to the end of the document.
- **Mandatory Positioning Specifiers (`[H]` over `[h]`):**
  - Always ensure `\usepackage{float}` is included in the preamble.
  - Prioritize `[H]` for all `figure` and `table` environments to anchor them strictly in-place as non-floating elements.
  - If `[H]` cannot be used, strictly use `[!h]` (never use `[htbp]`, unconstrained `[t]`, `[b]`, `[p]`, or omit position specifiers).
- **Float Queue Flushing & `\clearpage` Usage:**
  - **Conditional `\clearpage` Only:** The `\clearpage` command is used ONLY when a text is not paired directly with its figure. If text is directly paired with or immediately discusses a figure, keep them together inline and never insert `\clearpage`.
  - **Section Boundaries & Clusters:** Place `\clearpage` before major sections/chapters or large float clusters only when floats are decoupled from adjacent text, in order to flush pending floats and prevent the `"Too many unprocessed floats"` error.
- **Space Management & Clean, Compact Layout:**
  - **Maximize Space Management:** Prioritize efficient space utilization; eliminate unnecessary page breaks, sparse pages, and excessive vertical whitespace gaps.
  - **Centering Convention:** Use `\centering` (declaration), NEVER `\begin{center} ... \end{center}` inside floats, as `\begin{center}` injects unwanted vertical margins (`\topsep` / `\parsep`) that cause sparse pages and vertical gaps.
- **Canonical Float Skeleton:** Follow this exact sequence (`\centering` $\to$ content/box $\to$ `\caption` $\to$ `\label`):
  ```latex
  \begin{figure}[H]
    \centering
    \begin{imgframe}{Descriptive Title}
      \includegraphics[width=0.85\linewidth]{figures/example.png}
    \end{imgframe}
    \caption{Descriptive figure caption}
    \label{fig:unique_identifier}
  \end{figure}
  ```
  *(Note: `\label` must strictly follow or reside inside `\caption` to bind to the correct float counter instead of the parent section).*

## 2. Table Syntax, Line Alignment & Geometry
- **Strict Column Count:** For an $N$-column table (e.g., `{|c|c|c|}` or `{llr}`), every single content row MUST contain exactly $N - 1$ ampersand separators (`&`). Empty cells must explicitly retain spacing between ampersands (`&  &`). Never omit empty cells.
- **Row Termination:** Every row must be terminated with `\\` before any horizontal divider (`\hline`, `\cline`, or `booktabs` rules).
- **Clean Border Alignment (Mutually Exclusive):**
  - **Clean Booktabs:** When using `booktabs` (`\toprule`, `\midrule`, `\bottomrule`), never include vertical pipes (`|`) as they break line junctions.
  - **Grid Tables:** When using vertical borders (e.g., `{|l|c|r|}`), use `\hline` consistently for borders and headers.
- **Overflow Prevention & Wrapping:**
  - For cells containing multiline text or sentences, use paragraph columns (e.g., `p{4cm}` or `tabularx` with `X`) instead of single-line specifiers (`l`, `c`, `r`) to prevent column misalignment and margin blowout.
  - For wide tables, constrain width to `\linewidth` or `\textwidth` (using `tabularx` or `\resizebox{\linewidth}{!}{...}`).

## 3. Math Mode & Escaping Integrity
- **Text Escaping:** Always escape reserved LaTeX characters in text mode: `\%`, `\_`, `\&`, `\#`, `\$`, `\{`, `\}`.
  - **Crucial:** Ampersands in prose, titles, headings, and box arguments MUST be `\&`. An unescaped `&` in `\chapter{...}`, `\section{...}`, or `\begin{resultat}{...}` triggers `! Misplaced alignment tab character &`, corrupts the `.toc` file, and breaks subsequent compilation passes.
- **Math Mode Containment:** Never use `_` or `^` outside math mode (`$...$`).
- **Standard Math Environments:** Prefer standard `amsmath` environments (`equation`, `align*`, `gather`) over deprecated TeX primitives (`$$...$$`, `eqnarray`).
- **Units & Decimals:** Always use `\text{...}` with a thin space `\,` for units in math mode (e.g., `48.5\,\text{MPa}`). In French notation, wrap decimals in brackets `{,}` (e.g., `4{,}84`).
- **Heading Math & Hyperref Bookmarks:** If math or macro formatting appears inside `\section{...}` or `\caption{...}`, use `\texorpdfstring{$E=mc^2$}{E=mc^2}` to eliminate `Token not allowed in a PDF string` warnings.

## 4. Custom Box & Layout Integration (`customboxes.sty`)
- **Proper Nesting Hierarchy:**
  - Never place a floating `figure` or `table` inside a `tcolorbox`. Floats inside boxes trigger fatal LaTeX compilation errors.
  - Always place the box inside the float: `\begin{figure}[H] \centering \begin{imgframe}{Title} ... \end{imgframe} \caption{...} \label{...} \end{figure}`.
- **Component Signatures:**
  - `\begin{eqbox}{Equation Title}` (requires title)
  - `\begin{remarque}` (no arguments)
  - `\begin{hypothese}{Hypothesis Title}` (requires title)
  - `\begin{definition}{Term Name}` (requires title)
  - `\begin{resultat}{Key Finding}` (requires title)
  - `\begin{conclusioninter}{Synthesis Title}` (requires title)
  - `\begin{kpibox}{Metric Value}{Metric Label}` (requires two arguments, paired inside `tcbraster`)
  - `\begin{imgframe}[Optional Color]{Image Title}` (dynamic per-chapter color by default)
  - `\begin{premiumtable}{Table Title}` (requires title, paired with `tabularx`)

## 5. Anti-Hallucination & Package Synchronization
- **Standard CTAN Packages Only:** Restrict packages to verified, standard distributions: `amsmath`, `amssymb`, `graphicx`, `booktabs`, `geometry`, `hyperref`, `float`, `tabularx`, `caption`, `subcaption`, `enumitem`, `listings`, `tikz`, `pgfplots`, `customboxes`.
- **No Invented Macros:** Never invent commands, environments, or options that do not exist in standard LaTeX distributions.
- **Preamble Synchronization:** Never use a command requiring an external package without verifying or adding the required `\usepackage{...}`.
- **Load Order Integrity:** Load `hyperref` last among general packages (unless a package like `cleveref` explicitly demands loading after `hyperref`).
- **Geometry & Headheight:** Always specify `headheight=28pt` in `\geometry` when using `fancyhdr`.
- **PDF Minor Version:** Set `\pdfminorversion=7` as the very first line of `main.tex` to prevent PDF version mismatch warnings.

## 6. Surgical Editing & Workflow Protocol
- **Direct & Surgical Edits:** Amend source code directly and precisely at the target location. Do not rewrite whole unchanged files unless explicitly asked.
- **Zero Unnecessary Overhead:** Do not run unneeded tests, create temporary test files, or execute irrelevant diagnostic commands.
- **Cache Clean on Syntax Break:** If an unescaped character corrupts `.aux` or `.toc`, run a clean pass to purge auxiliary files before re-compiling.
- **Multi-Pass Compilation:** Always ensure at least two passes are executed (`pdflatex` or `latexmk`) to sync labels, table of contents, and references.
- **Concise Communication:** Deliver the exact corrected LaTeX code immediately with minimal explanation.
