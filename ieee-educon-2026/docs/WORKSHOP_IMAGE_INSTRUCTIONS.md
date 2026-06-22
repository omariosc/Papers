# Workshop Image File Preparation

## Status: Integrated into Paper
The workshop photo has been successfully integrated into `conference_101719.tex` as **Figure 5** (lines 190-195).

## Required Action Before Compilation

To compile the paper successfully, you must save the workshop image file in the correct format:

### Step 1: Save the Image
Save the workshop photo (Image #1 from the conversation) as one of the following formats:
- **Preferred:** `workshop1_photo.pdf` (vector format, best quality)
- **Alternative:** `workshop1_photo.jpg` (raster format, ensure high resolution)
- **Alternative:** `workshop1_photo.png` (raster format, ensure high resolution)

### Step 2: Location
Place the image file in the `figures/` directory:
```
/Users/scsoc/Library/CloudStorage/OneDrive-UniversityofLeeds/University/PhD/Conferences/IEEE EDUCON 2026/figures/
```
**Full path:** `figures/workshop1_photo.pdf` or `figures/workshop1_photo.jpg`

### Step 3: IEEE Conference Requirements

Ensure the image meets IEEE requirements:
- **Resolution:** Minimum 300 DPI (600 DPI preferred)
- **Format:** PDF, EPS, PNG, or JPG accepted
- **Color:** Test in grayscale to ensure visibility if printed in black & white
- **Size:** Will be displayed at 0.48\textwidth (approximately half page width)

### Step 4: Privacy Verification
✅ Caption includes: "Participants consented to photography"
- Verify that all visible participants in the photo consented to publication
- If needed, blur faces using image editing software before saving

## Current Paper Status

With the image integrated, the paper now includes:

**Figures:**
1. Figure 1: Workshop attendance distribution (`figures/figure1_attendance.pdf`)
2. Figure 2: Participant disciplines (`figures/figure2_disciplines.pdf`)
3. Figure 3: Satisfaction ratings (`figures/figure3_satisfaction.pdf`)
4. Figure 4: Learning interests (`figures/figure4_interests.pdf`)
5. **Figure 5: Workshop photo** (`figures/workshop1_photo.pdf` or `.jpg`) ← NEW

**Tables:**
1. Table I: Workshop logistics (`sections/table1_logistics.tex`)
2. Table II: Participant backgrounds (`sections/table2_backgrounds.tex`)
3. Table III: Qualitative feedback themes (`sections/table3_feedback.tex`)

**Total Line Count:** 234 lines

## LaTeX Reference in Paper

The image is referenced at line 188:
```latex
The in-person workshops attracted full capacity attendance, as illustrated in
Figure~\ref{fig:workshop_photo}. The packed computer labs demonstrated the
unexpected demand that necessitated the capacity upgrade from 39 to 100 seats,
providing visual evidence of successful democratization beyond traditional
computer science audiences.
```

Figure definition at lines 190-195:
```latex
\begin{figure}[htbp]
\centering
\includegraphics[width=0.48\textwidth]{workshop1_photo}
\caption{Workshop 1 in-person session showing participants engaged in hands-on AI
experimentation at individual computer workstations. The diverse group and full
attendance illustrate the workshop series' success in reaching non-specialist
students across disciplines. Participants consented to photography.}
\label{fig:workshop_photo}
\end{figure}
```

## Compilation Notes

After saving the image file, compile with:
```bash
pdflatex conference_101719.tex
bibtex conference_101719
pdflatex conference_101719.tex
pdflatex conference_101719.tex
```

If the image file is missing, you'll see an error like:
```
! LaTeX Error: File `workshop1_photo' not found.
```

This is expected until you save the image file in the directory.

---

**Created:** November 15, 2025
**Purpose:** Instructions for preparing workshop photo for paper compilation
