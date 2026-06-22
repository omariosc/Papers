#!/bin/bash
# Anonymize paper for blind review submission
# Removes author name, institution, and identifiable references

INPUT="conference_101719.tex"
OUTPUT="conference_101719_anonymous.tex"

echo "Anonymizing paper for blind review..."
echo "Input:  $INPUT"
echo "Output: $OUTPUT"

# Create anonymized copy
cat "$INPUT" | \
  # Remove author name
  sed 's/Omar Choudhry/[Author Name Withheld for Review]/g' | \
  sed 's/O\.Choudhry@leeds\.ac\.uk/[Email Withheld for Review]/g' | \
  # Remove institution
  sed 's/University of Leeds/[Institution Withheld for Review]/g' | \
  sed 's/Leeds, United Kingdom/[Location Withheld for Review]/g' | \
  # Remove ORCID
  sed 's/ORCID: 0000-0003-4434-3550/ORCID: [Withheld for Review]/g' | \
  # Replace Leeds references in text
  sed 's/Leeds Artificial Intelligence Society/[Institution] Artificial Intelligence Society/g' | \
  sed 's/at the University of Leeds/at [institution]/g' | \
  sed 's/Leeds/[institution]/g' | \
  # Anonymize acknowledgments section
  sed 's/The author thanks/The authors thank/g' | \
  sed 's/University of Leeds for supporting/[institution] for supporting/g' \
  > "$OUTPUT"

echo ""
echo "✓ Anonymization complete!"
echo ""
echo "Changes made:"
echo "  - Author name → [Author Name Withheld for Review]"
echo "  - Email → [Email Withheld for Review]"
echo "  - University of Leeds → [Institution Withheld for Review]"
echo "  - ORCID → [Withheld for Review]"
echo "  - All 'Leeds' references → [institution]"
echo ""
echo "IMPORTANT: Please review $OUTPUT manually to ensure all identifying"
echo "information has been removed before submission!"
echo ""
echo "To compile anonymized version:"
echo "  pdflatex $OUTPUT"
echo "  bibtex conference_101719_anonymous"
echo "  pdflatex $OUTPUT"
echo "  pdflatex $OUTPUT"
