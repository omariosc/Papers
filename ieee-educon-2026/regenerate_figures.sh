#!/bin/bash
# Regenerate all figures with Type 1/TrueType fonts (not Type 3)

cd "$(dirname "$0")"

echo "=== Regenerating Figures with Type 1/TrueType Fonts ==="
echo ""

# Run the figure generation script
echo "Running generate_figures.py..."
cd scripts
python3 generate_figures.py

# Move figures to figures directory
echo ""
echo "Moving figures to figures/ directory..."
mv figure2_disciplines.pdf ../figures/
mv figure3_satisfaction.pdf ../figures/
mv figure4_interests.pdf ../figures/

cd ..

echo ""
echo "=== Figures regenerated ==="
echo ""
echo "Files created:"
echo "  - figures/figure2_disciplines.pdf"
echo "  - figures/figure3_satisfaction.pdf"
echo "  - figures/figure4_interests.pdf"
echo ""

# Check if pdffonts is available for verification
if command -v pdffonts &> /dev/null; then
    echo "=== Verifying Fonts in Figures ==="
    echo ""

    for fig in figures/figure2_disciplines.pdf figures/figure3_satisfaction.pdf figures/figure4_interests.pdf; do
        if [ -f "$fig" ]; then
            echo "Checking $fig:"
            pdffonts "$fig"
            echo ""
        fi
    done

    echo "All fonts should be 'Type 1' or 'TrueType', NOT 'Type 3'"
else
    echo "Note: Install poppler-utils (pdffonts) to verify font types:"
    echo "  brew install poppler   (macOS)"
    echo "  apt install poppler-utils   (Linux)"
fi

echo ""
echo "Upload these new figures to Overleaf and recompile!"
