#!/usr/bin/env python3
"""
Anonymize conference paper for blind review submission.
Removes author information and institutional identifiers.
"""

import re
import sys
from pathlib import Path

def anonymize_paper(input_file, output_file):
    """
    Anonymize paper by replacing identifying information.

    Args:
        input_file: Path to original .tex file
        output_file: Path to output anonymized .tex file
    """

    # Read the input file
    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Track changes made
    changes = []

    # Define replacements (pattern, replacement, description)
    replacements = [
        # Author information
        (r'Omar Choudhry', '[Author Name Withheld for Review]', 'Author name'),
        (r'O\.Choudhry@leeds\.ac\.uk', '[Email Withheld for Review]', 'Email address'),
        (r'ORCID: 0000-0003-4434-3550', 'ORCID: [Withheld for Review]', 'ORCID'),

        # Institution - specific phrases first
        (r'University of Leeds Artificial Intelligence Society',
         '[Institution] Artificial Intelligence Society', 'AI Society reference'),
        (r'at the University of Leeds', 'at [institution]', 'University context'),
        (r'University of Leeds', '[Institution Withheld for Review]', 'University name'),
        (r'Leeds, United Kingdom', '[Location Withheld for Review]', 'Location'),

        # Generic Leeds references (but not in compound words)
        (r'\bLeeds\b', '[institution]', 'Leeds references'),

        # Acknowledgments
        (r'The author thanks', 'The authors thank', 'Acknowledgment section'),

        # GitHub repository (optional - might be identifying)
        # Uncomment if you want to anonymize this too:
        # (r'https://github\.com/omariosc/aisoc-workshops',
        #  '[Repository URL Withheld for Review]', 'GitHub repository'),
        # (r'\\cite\{choudhry2025aisoc\}', '[1]', 'Self-citation'),
    ]

    # Apply replacements and track changes
    original_content = content
    for pattern, replacement, description in replacements:
        matches = len(re.findall(pattern, content))
        if matches > 0:
            content = re.sub(pattern, replacement, content)
            changes.append(f"  • {description}: {matches} instance(s) replaced")

    # Write anonymized content
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(content)

    return changes

def main():
    """Main function to run anonymization."""

    input_file = Path('conference_101719.tex')
    output_file = Path('conference_101719_anonymous.tex')

    print("=" * 60)
    print("Paper Anonymization for Blind Review")
    print("=" * 60)
    print(f"Input:  {input_file}")
    print(f"Output: {output_file}")
    print()

    if not input_file.exists():
        print(f"ERROR: Input file '{input_file}' not found!")
        print(f"Please run this script from the project directory.")
        sys.exit(1)

    # Perform anonymization
    changes = anonymize_paper(input_file, output_file)

    # Report changes
    print("Changes made:")
    for change in changes:
        print(change)

    print()
    print("=" * 60)
    print("✓ Anonymization complete!")
    print("=" * 60)
    print()
    print("IMPORTANT REMINDERS:")
    print("1. Review the anonymized file manually to ensure all")
    print("   identifying information has been removed")
    print("2. Check for any institution-specific references in:")
    print("   - Building names (e.g., 'Clarendon Building')")
    print("   - Local project names")
    print("   - Self-citations in references")
    print("3. Consider anonymizing GitHub repository URL if needed")
    print()
    print("To compile anonymized version:")
    print(f"  pdflatex {output_file.stem}")
    print(f"  bibtex {output_file.stem}")
    print(f"  pdflatex {output_file.stem}")
    print(f"  pdflatex {output_file.stem}")
    print()

if __name__ == '__main__':
    main()
