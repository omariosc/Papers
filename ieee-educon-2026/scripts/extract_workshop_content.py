#!/usr/bin/env python3
"""
Extract content from workshop PowerPoint presentations
"""

from pptx import Presentation
import os
import json

workshop_dir = "/Users/scsoc/Library/CloudStorage/OneDrive-UniversityofLeeds/Documents/Portfolio/Work Experience/AI Society/Workshops/2024 2025 Semester 2"

workshops = {
    1: "1 Introduction to AI/Workshop 1.pptx",
    2: "2 Buliding a Machine Learning Pipeline/Workshop 2.pptx",
    3: "3 Neural Networks/Workshop 3.pptx",
    4: "4 Ethics of AI/Workshop 4.pptx",
    5: "5 AI Mini-Hackathon/Workshop 5.pptx",
    6: "6 AI Project Showcase/Workshop 6.pptx",
}

def extract_text_from_pptx(pptx_path):
    """Extract all text from a PowerPoint file"""
    prs = Presentation(pptx_path)
    slides_content = []

    for slide_num, slide in enumerate(prs.slides, 1):
        slide_text = []
        slide_title = ""

        # Extract title
        if slide.shapes.title:
            slide_title = slide.shapes.title.text

        # Extract all text from shapes
        for shape in slide.shapes:
            if hasattr(shape, "text"):
                text = shape.text.strip()
                if text and text != slide_title:  # Avoid duplicating title
                    slide_text.append(text)

        slides_content.append({
            "slide_number": slide_num,
            "title": slide_title,
            "content": slide_text
        })

    return slides_content

# Extract content from all workshops
all_workshops = {}

for ws_num, ws_file in workshops.items():
    pptx_path = os.path.join(workshop_dir, ws_file)

    print(f"\n{'='*70}")
    print(f"WORKSHOP {ws_num}: {os.path.dirname(ws_file)}")
    print(f"{'='*70}")

    if os.path.exists(pptx_path):
        try:
            slides = extract_text_from_pptx(pptx_path)
            all_workshops[ws_num] = slides

            print(f"Total slides: {len(slides)}")
            print(f"\nSummary of slide titles:")
            for slide in slides[:10]:  # Show first 10 titles
                print(f"  Slide {slide['slide_number']}: {slide['title']}")
            if len(slides) > 10:
                print(f"  ... and {len(slides) - 10} more slides")

        except Exception as e:
            print(f"Error reading {ws_file}: {e}")
    else:
        print(f"File not found: {pptx_path}")

# Save to JSON for reference
output_path = "workshops_content.json"
with open(output_path, 'w', encoding='utf-8') as f:
    json.dump(all_workshops, f, indent=2, ensure_ascii=False)

print(f"\n\nContent saved to {output_path}")

# Create a markdown summary
md_output = "# Workshop Content Summary\n\n"

for ws_num in sorted(all_workshops.keys()):
    slides = all_workshops[ws_num]
    md_output += f"## Workshop {ws_num}: {os.path.dirname(workshops[ws_num])}\n\n"
    md_output += f"**Total slides:** {len(slides)}\n\n"
    md_output += "**Key topics:**\n"

    for slide in slides:
        if slide['title']:
            md_output += f"- {slide['title']}\n"
            # Add first few content points
            for content in slide['content'][:2]:
                if len(content) < 100:  # Only short points
                    md_output += f"  - {content}\n"

    md_output += "\n"

with open("workshops_content_summary.md", 'w', encoding='utf-8') as f:
    f.write(md_output)

print("Summary saved to workshops_content_summary.md")
