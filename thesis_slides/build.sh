#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

COMPILER=""
if command -v tectonic >/dev/null 2>&1; then
    COMPILER="tectonic"
elif [[ -x "$HOME/.local/bin/tectonic" ]]; then
    COMPILER="$HOME/.local/bin/tectonic"
else
    echo "Error: tectonic not found"
    exit 1
fi

echo "Compiling slides.tex with $COMPILER..."
"$COMPILER" slides.tex

if [[ -f "slides.pdf" ]]; then
    PAGES=$(python3 -c "import PyPDF2; print(len(PyPDF2.PdfReader('slides.pdf').pages))" 2>/dev/null || echo "N/A")
    SIZE_MB=$(awk -v b="$(stat -c%s slides.pdf)" 'BEGIN { printf "%.2f MB", b / 1048576 }')
    echo "✅ Built $SCRIPT_DIR/slides.pdf ($PAGES pages, $SIZE_MB)"
fi
