#!/usr/bin/env bash
# ==============================================================================
# Script: build.sh
# Purpose: Compile the prototype-focused LaTeX thesis report into main.pdf
# Works with: Tectonic (recommended) or XeLaTeX fallback
# ==============================================================================

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "=========================================================="
echo " 🎓 FL-IoT-IDS Prototype Thesis Report PDF Builder"
echo "=========================================================="
echo "Working directory: $SCRIPT_DIR"

COMPILER=""
if command -v tectonic >/dev/null 2>&1; then
    COMPILER="tectonic"
elif [[ -x "$HOME/.local/bin/tectonic" ]]; then
    COMPILER="$HOME/.local/bin/tectonic"
elif command -v xelatex >/dev/null 2>&1; then
    COMPILER="xelatex"
else
    echo "❌ Error: Neither 'tectonic' nor 'xelatex' was found in PATH."
    exit 1
fi

COMPILER_VER=$("$COMPILER" --version 2>&1 | head -n 1)
echo "Using compiler: $COMPILER ($COMPILER_VER)"

REQUIRED_SECTIONS=(
    "main.tex"
    "references.bib"
    "00_frontmatter/cover.tex"
    "00_frontmatter/abstract.tex"
    "00_frontmatter/acronyms.tex"
    "01_introduction/introduction.tex"
    "02_literature_review/literature_review.tex"
    "03_methodology/methodology.tex"
    "04_implementation/implementation.tex"
    "05_results_discussions/results_discussions.tex"
    "06_conclusions/conclusions.tex"
    "07_appendices/appendix_a.tex"
    "07_appendices/appendix_b.tex"
    "07_appendices/appendix_c.tex"
)

for sec in "${REQUIRED_SECTIONS[@]}"; do
    if [[ ! -f "$sec" ]]; then
        echo "❌ Missing section: $sec"
        exit 1
    fi
done
echo "✅ All modular sections verified."

START_TIME=$(date +%s)
if [[ "$COMPILER" == *"tectonic"* ]]; then
    "$COMPILER" main.tex
else
    xelatex -interaction=nonstopmode main.tex
    bibtex main
    xelatex -interaction=nonstopmode main.tex
    xelatex -interaction=nonstopmode main.tex
fi
END_TIME=$(date +%s)
ELAPSED=$((END_TIME - START_TIME))

if [[ -f "main.pdf" ]]; then
    SIZE_BYTES=$(stat -c%s "main.pdf")
    SIZE_MB=$(awk -v b="$SIZE_BYTES" 'BEGIN { printf "%.2f MB", b / 1048576 }')
    PAGES="N/A"
    if python3 -c "import PyPDF2" >/dev/null 2>&1; then
        PAGES=$(python3 -c "import PyPDF2; print(len(PyPDF2.PdfReader('main.pdf').pages))" 2>/dev/null || echo "N/A")
    fi
    echo "=========================================================="
    echo " 🎉 Build Successful!"
    echo " Output: $SCRIPT_DIR/main.pdf"
    echo " Size:   $SIZE_MB"
    echo " Pages:  $PAGES pages"
    echo " Time:   ${ELAPSED}s"
    echo "=========================================================="
else
    echo "❌ Error: main.pdf was not generated."
    exit 1
fi
