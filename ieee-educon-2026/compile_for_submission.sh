#!/bin/bash
# Compile paper for IEEE EDUCON 2026 submission with proper PDF compliance
# This ensures: no bookmarks, no links, Type 1 fonts only

cd "$(dirname "$0")"

echo "=== Compiling IEEE EDUCON 2026 Paper ==="
echo "Ensuring compliance: no bookmarks, no links, Type 1 fonts"
echo ""

# Clean previous builds
echo "Cleaning previous build files..."
rm -f conference_101719.aux conference_101719.bbl conference_101719.blg
rm -f conference_101719.log conference_101719.out conference_101719.pdf

# Compile with pdflatex
echo ""
echo "Running pdflatex (pass 1)..."
pdflatex -interaction=nonstopmode conference_101719.tex

echo ""
echo "Running bibtex..."
bibtex conference_101719

echo ""
echo "Running pdflatex (pass 2)..."
pdflatex -interaction=nonstopmode conference_101719.tex

echo ""
echo "Running pdflatex (pass 3 - final)..."
pdflatex -interaction=nonstopmode conference_101719.tex

echo ""
echo "=== Compilation complete ==="
echo ""
echo "Output: conference_101719.pdf"
echo ""
echo "Before submitting, verify PDF compliance:"
echo "1. No bookmarks (check PDF bookmarks panel)"
echo "2. No clickable links (test clicking references/URLs)"
echo "3. All fonts embedded as Type 1 or TrueType (check Document Properties > Fonts)"
echo ""
echo "To check fonts in PDF:"
echo "  pdffonts conference_101719.pdf"
echo ""
echo "All fonts should show 'Type 1' or 'TrueType', NOT 'Type 3'"
