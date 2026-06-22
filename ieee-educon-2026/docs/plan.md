# IEEE EDUCON 2026 Conference Paper - Comprehensive Plan

## Paper Title
**Reflections from a Free Workshop Series Teaching Artificial Intelligence to Non-Specialists**

## Paper Topic
**Equity, Diversity, and Inclusion (EDI) in Engineering Education**

---

## Executive Summary

This plan outlines the complete development process for an IEEE EDUCON 2026 conference paper documenting a free, five-session AI workshop series at the University of Leeds. The workshops attracted 343 participants from 16 disciplines, achieving 93.8% satisfaction ratings, and demonstrating how systematic workshop-based approaches can democratize AI education beyond traditional computer science departments.

---

## Key Context & Background

### AI Society Context
- **Re-founding**: The AI Society at the University of Leeds was inactive for some time but was re-founded in 2024
- **Mission**: To create an AI Hub connecting all different groups and communities doing AI/ML research
- **Membership**: Over 300 members at the time of workshop series
- **Strategic Decision**: With such large membership, decided to cater towards audience less likely to attend advanced technical talks and focus on more fundamental concepts

### Workshop Motivation & Philosophy

**Background/Motivation:**
- With widespread adoption of AI, it has become a household term
- Mixed emotions in public discourse: worries about job losses, AGI taking over, etc.
- Workshops aimed to demystify AI and encourage attendees to further their journey with learning and implementing it

**Pedagogical Approach:**
- **Theoretical focus** rather than tool-specific training
- Important to teach properly to non-technical audience using:
  - Simple language
  - Examples and analogies
  - Facilitated discussion opportunities
- Benefits:
  - More accessible to diverse backgrounds
  - Makes self-learning post-attendance of workshops easier
  - Develops conceptual understanding rather than tool dependency

### Post-Workshop Engagement

**Consultation Service:**
- After workshops, participants could reach out for consultation on projects
- **Collaborated on 5 projects** across different disciplines:
  1. Chemical Engineering
  2. Geology
  3. Finance
  4. Computer Science
  5. [Fifth project discipline to be identified from data]

**Continued Engagement:**
- Regular consultations and discussions continued with participants
- Invitations to more technical and applied talks run by the AI Society
- Created pathway from foundational to advanced learning

### Logistics Highlights

**Room Capacity Challenge:**
- Initial venue: 39 capacity
- Far exceeded capacity in Workshop 1 (estimated not everyone from registration would attend)
- **Upgraded to room with sizeable capacity of 100** for subsequent workshops
- Demonstrates unexpected demand and success of democratization approach

**Workshop 6 Specifics:**
- Hybrid format (both online and in-person simultaneous)
- Same time for both formats

---

## IEEE Formatting Requirements

### From IEEEtran_HOWTO.pdf

**Document Class:**
```latex
\documentclass[conference]{IEEEtran}
```

**Key Constraints:**
- Two-column format throughout
- 10pt default font (conference mode)
- No `\thanks`, `\IEEEPARstart`, or biographies in conference mode
- Abstract: No math, symbols, or citations
- Keywords: Use `\begin{IEEEkeywords}...\end{IEEEkeywords}`

**Figures & Tables:**
- Graphics: EPS or PDF vector format preferred
- Figure captions BELOW figures (centered in conference mode)
- Table captions ABOVE tables
- Use `\centering` not `center` environment

**References:**
- IEEEtran BibTeX style
- Number consecutively in brackets [1], [2], etc.
- Sentence punctuation follows bracket

**Author Block (Conference):**
- Uses `\IEEEauthorblockN{}` and `\IEEEauthorblockA{}`
- Tabular environment for multiple authors

---

## Current Assets

### Existing Files
1. **conference_101719.tex** - LaTeX template with:
   - Long abstract (343 words) in comments (lines 1-3)
   - Structured IEEE EDUCON abstract in comments (lines 5-14)
   - Template content to be replaced

2. **Notes.md** - Workshop descriptions, dates, times, venues

3. **feedback.md** - Summarized feedback from Workshops 1 and 2

4. **feedback.xlsx** - Detailed feedback with THREE sheets:
   - Sheet 1 (Form Responses 3): Workshop 2 feedback
   - Sheet 2 (Form Responses 2): External attendees (non-Leeds emails)
   - Sheet 3 (Form Responses 1): Workshop 1 feedback

5. **tickets.csv** - Registration/ticket sales data (343 total registrations)

6. **IEEEtran_HOWTO.pdf** - Complete LaTeX formatting guide

### GitHub Repository Reference (Already Formatted)
```
[1] O. Choudhry, "AISoc Workshops (Semester 2 2024/2025)," GitHub repository, 2025. [Online]. Available: https://github.com/omariosc/aisoc-workshops. [Accessed: 03 Aug. 2025].
```

---

## Registration Data Summary (from tickets.csv)

### Total Registrations: 343 participants

| Workshop | In-Person | Online | Total |
|----------|-----------|--------|-------|
| Workshop 1: Intro to AI | 57 | 11 | 68 |
| Workshop 2: ML Pipeline | 61 | 20 | 81 |
| Workshop 3: Neural Networks | 64 | 13 | 77 |
| Workshop 4: Ethics of AI | 52 | 8 | 60 |
| Workshop 5: Mini-Hackathon | 57 | 3 | 60 |
| Workshop 6: Showcase (Hybrid) | 33 | - | 33 |
| **TOTAL** | **291** | **52** | **343** |

**Key Insights:**
- 85% preferred in-person attendance
- Peak registration: Workshop 2 (81 total)
- Significant drop in online attendance for Workshop 5 (only 3)
- Notable drop-off for Workshop 6 (33 vs 57-64 earlier)
- Average: 57 in-person attendees per session (excluding Workshop 6)

---

## Feedback Summary (from feedback.md)

### Workshop 1 Feedback

**Participant Background:**
- **Postgraduate/Research:** MSc Data Science, Advanced Computer Science (AI), Food Product Innovation, Artificial Intelligence, PhD Culture Studies, PhD Food Science and Nutrition, Research Fellow
- **Undergraduate:** BSc Computer Science (Year 1), Law LLB (1st year), MBChB Medicine (3rd year), BEng Mechanical Engineering (2nd year), IFY Computer Science, LUBS (Year 1)
- **Other:** Alumnus
- **Total: 16+ distinct academic disciplines**

**What Participants Enjoyed Most:**
- Interactivity and hands-on experience (Teachable Machine experiment, Google AI website)
- Basic theory and simplified introductory overview
- Content coverage and pace
- Discussions on ethics and AI uses
- Clear instructions and video recording
- Meeting diverse people interested in AI

**What Participants Want to Learn More About:**
- **Technical:** Coding, AI models demonstrations, strengths/limitations, evaluation methods
- **Specific Disciplines:** Deep Learning, Data Science, NLP, Computer Vision
- **Applications:** AI evolution, diverse uses, healthcare applications, good prompting techniques
- **Ethics:** Cultural politics/ethical considerations, job opportunities in AI

**Suggestions for Improvement:**
- **Content Balance:** Mixed requests - some wanted more coding/hands-on, others preferred theory-only
- **Session Length:** Multiple requests to make sessions longer (1 hour insufficient)
- **Logistics:**
  - Hearing issues from back until microphone used
  - Room crowded, not facilitating interaction
  - Distractions from some participants
  - Better seating arrangements for computer access
- **Level Adjustment:** Some wanted more advanced content, others wanted really basic information
- **Positive:** Many said it was "great" or "perfect" with no suggestions

### Workshop 2 Feedback

**Participant Background:**
- BSc Computer Science, Biomedical Science
- MSc Business Analytics & Decision Sciences
- MA Digital Media
- Online Digital Education Service attendees

**What Participants Enjoyed Most:**
- Clarity of explanations
- Breadth of knowledge covered
- Speaker's subject knowledge
- Good pace of discussions
- "Everything"

**What Participants Want to Learn More About:**
- Computer Vision
- Bias and transparency in AI
- Case studies: AI applications in health, education, business sectors

**Suggestions for Improvement:**
- Divide complex topics into multiple workshops
- Future topic suggestion: Text analysis and its role in business

---

## Workshop Structure & Logistics

### Global Workshop Descriptions & Goals

**Suitable for:** All students and staff

**Workshop Goals:**
1. Demystify Artificial Intelligence
2. Provide foundation in AI concepts and ethical considerations
3. Foster problem-solving and critical thinking through real-world applications
4. Empower students to explore further educational opportunities in AI

### Workshop Series Details

| # | Workshop Title | In-Person Date/Time | Online Date/Time | Venue (In-Person) | Format |
|---|----------------|---------------------|------------------|-------------------|--------|
| 1 | Introduction to AI | Tue 28 Jan 5:00-6:00PM | Sat 15 Feb 11:00AM-12:00PM | Sir William Henry Bragg Building | Alternating |
| 2 | Building a Machine Learning Pipeline | Tue 4 Feb 5:00-6:00PM | Sat 22 Feb 11:00AM-12:00PM | Clarendon Building Cluster GR.07 | Alternating |
| 3 | Neural Networks | Tue 11 Feb 5:00-6:00PM | Sat 1 Mar 11:00AM-12:00PM | Clarendon Building Cluster GR.07 | Alternating |
| 4 | Ethics of AI | Tue 18 Feb 5:00-6:00PM | Sat 8 Mar 11:00AM-12:00PM | Clarendon Building Cluster GR.07 | Alternating |
| 5 | AI Mini-Hackathon | Tue 25 Feb 5:00-6:00PM | Sat 15 Mar 11:00AM-12:00PM | Clarendon Building Cluster GR.07 | Alternating |
| 6 | AI Project Showcase | Tue 29 Apr 5:00-6:00PM | Tue 29 Apr 5:00-6:00PM | Clarendon GR.07 + Online Teams | **Hybrid** |

### Workshop Descriptions

**Workshop 1: Introduction to AI**
- Learn about the fundamentals powering everyday technology
- Covering the basics of AI & ML
- Real-world applications
- Process from idea inception to deployment

**Workshop 2: Building a Machine Learning Pipeline**
- How to go from real-world data to producing useful predictions
- Technical details with practical coding exercises
- Linear regression, logistic regression, decision trees

**Workshop 3: Neural Networks**
- Simple and intuitive understanding of neural networks
- Code-based implementations

**Workshop 4: Ethics of AI**
- Most insightful and thought-provoking session
- Critical ethical considerations

**Workshop 5: AI Mini-Hackathon**
- Capstone group project
- Consolidate learning from all workshops

**Workshop 6: AI Project Showcase (Hybrid)**
- Opportunity to showcase work from hackathon
- Simultaneous online and in-person participation

### Logistics Notes
- **Bi-weekly schedule** alternating between in-person and online
- **Room upgrade:** Workshop 1 started in 39-capacity venue, upgraded to 100-capacity due to unexpected high attendance
- **Accessibility:** Multiple format options (in-person weekday evenings, online weekend mornings)
- Workshop 6: First hybrid session with simultaneous delivery

---

## Proposed Paper Structure

### I. INTRODUCTION (~2 pages)
- **Hook:** Rise of AI creating demand for AI literacy beyond CS departments
- **Problem Statement:**
  - Most university AI education in expensive, technical degree programs
  - Excludes non-technical students → equity gap
  - Need for democratized AI education
- **AI Society Context:**
  - Re-founded in 2024 after period of inactivity
  - Goal: AI Hub connecting research groups/communities
  - 300+ memberships
  - Strategic decision to serve non-advanced audience
- **Workshop Initiative:**
  - Free workshop series to address gap
  - Demystify AI amid household adoption and mixed public emotions
  - Encourage learning journey while addressing concerns (job losses, AGI)
- **Research Questions:**
  - Can structured workshops effectively deliver AI literacy to diverse students?
  - What pedagogical approaches work for non-technical audiences?
  - Is this model scalable and replicable?
- **Paper Overview:** Structure of remaining sections

### II. BACKGROUND & RELATED WORK (~1.5 pages)
- **AI Education Landscape:**
  - Current state in higher education
  - Barriers to access (cost, technical prerequisites)
- **Interdisciplinary AI Education:**
  - Importance across disciplines (law, medicine, humanities)
  - Challenges in delivery
- **EDI in Engineering Education:**
  - Equity, diversity, inclusion imperatives
  - Role of accessible learning opportunities
- **Workshop-Based Learning:**
  - Pedagogical effectiveness
  - Community building benefits
- **Gap in Literature:** Need for documented, replicable models

### III. METHODOLOGY (~2 pages)

**A. Pedagogical Design Philosophy**
- **Theoretical over tool-specific approach:**
  - Rationale: Conceptual understanding for diverse backgrounds
  - Simple language, examples, analogies
  - Facilitates discussion
  - Enables self-learning post-workshop
  - Avoids tool dependency
- **Integrated ethics throughout** (not just Workshop 4)
- **Progressive curriculum structure**

**B. Workshop Design**
- Five-session series structure
- Session learning objectives
- Bi-weekly schedule rationale
- Hybrid delivery model (alternating + final hybrid)

**C. Participant Recruitment**
- Target: Non-specialist undergraduates and postgraduates
- Channels: AI Society networks, academic departments, social media
- **Free access** to remove financial barriers
- No prerequisites to maximize accessibility

**D. Data Collection Methods**
- Post-workshop surveys (Workshops 1 & 2 documented)
- Registration data (tickets.csv)
- Qualitative feedback (open-ended questions)
- Observational data on engagement

### IV. IMPLEMENTATION (~1.5 pages)

**A. Curriculum Content**
- Workshop 1: Introduction to AI
  - Fundamentals, everyday applications
  - Teachable Machine hands-on activity
- Workshop 2: Building ML Pipeline
  - Data to predictions workflow
  - Linear/logistic regression, decision trees
- Workshop 3: Neural Networks
  - Intuitive explanations
  - Code-based implementations
- Workshop 4: Ethics of AI
  - Ethical considerations and implications
  - Thought-provoking discussions
- Workshop 5: Mini-Hackathon
  - Capstone group project
  - Consolidation of learning
- Workshop 6: Project Showcase
  - Student presentations
  - Hybrid format

**B. Delivery Logistics**
- **Venue:** Sir William Henry Bragg → Clarendon Building
- **Capacity management:** 39 → 100 capacity upgrade
  - Initial underestimation of demand
  - Demonstrates democratization success
- **Format options:**
  - In-person: Weekday evenings (5-6PM)
  - Online: Weekend mornings (11AM-12PM)
  - Workshop 6: Simultaneous hybrid
- **Resources:** Video recordings, GitHub materials

**C. Post-Workshop Support**
- **Consultation service offered**
- **5 collaborative projects** across disciplines:
  - Chemical Engineering
  - Geology
  - Finance
  - Computer Science
  - [Fifth to be identified]
- **Regular consultations** continued
- **Progression pathway:** Invitations to advanced AI Society technical talks

### V. RESULTS (~2.5 pages)

**A. Participation Metrics**
- **Total registrations: 343 participants**
- **Breakdown:** 291 in-person (85%), 52 online (15%)
- **Distribution across workshops:**
  - Peak: Workshop 2 (81 registrations)
  - Average: 68.6 per workshop
  - Notable: Workshop 5 online drop to 3, Workshop 6 overall drop to 33
- **Discipline diversity:** 16+ distinct academic backgrounds
  - STEM: Computer Science, Mechanical Engineering, Biomedical Science
  - Medicine: MBChB students
  - Social Sciences: Law, Culture Studies, LUBS
  - Sciences: Food Science and Nutrition
  - Business: Business Analytics & Decision Sciences
  - Humanities/Arts: Digital Media
  - All study levels: Undergraduate (Years 1-3), Postgraduate (MSc, PhD), Research Fellows, Alumni

**[Figure 1: Workshop Attendance Distribution]**
**[Figure 2: Participant Discipline Distribution]**
**[Table I: Workshop Logistics Summary]**
**[Table II: Participant Background Summary]**

**B. Satisfaction & Engagement**
- **Overall satisfaction: 93.8% rated quality 4-5/5**
- **Positive feedback themes:**
  - Interactivity and hands-on elements (Teachable Machine)
  - Clarity of explanations for non-specialists
  - Good pace and content coverage
  - Ethics discussions valued
  - Interdisciplinary networking opportunities
  - Clear instructions and recorded sessions

**[Figure 3: Satisfaction Ratings Visualization]**

**C. Learning Outcomes & Interests**
- **Self-reported understanding gains**
- **Interest in advanced topics:**
  - Natural Language Processing (NLP)
  - Computer Vision
  - AI in Healthcare
  - Deep Learning techniques
  - Bias and transparency
- **Application domains requested:**
  - Health sector applications
  - Education applications
  - Business/finance applications
  - Research methodologies

**[Figure 4: Learning Interest Topics]**
**[Table III: Feedback Themes Summary]**

**D. Post-Workshop Impact**
- **5 collaborative projects** initiated across diverse disciplines
- **Sustained consultations** beyond workshop series
- **Progression to advanced content:**
  - Participants invited to technical AI Society talks
  - Created learning pathway from foundational to specialized
- **Community building:** Continued engagement and networking

**E. Challenges Identified**
- **Heterogeneous audience needs:**
  - Some requested more coding/hands-on
  - Others preferred theory-only
  - Range from "really basic" to "more advanced" requests
- **Session length:** Multiple requests for longer sessions (1 hour insufficient)
- **Logistics:**
  - Initial room capacity vastly exceeded
  - Acoustics issues (before microphone used)
  - Crowding affecting interaction
  - Online vs in-person engagement differences
- **Retention:** Drop-off from 64-81 registrations (Workshops 2-3) to 33 (Workshop 6)

### VI. DISCUSSION (~2 pages)

**A. Success Factors**
- **Removal of financial barriers:**
  - Free access enabled broad participation
  - 343 registrations demonstrate demand
- **Pedagogical approach effectiveness:**
  - Theoretical focus accessible to non-technical students
  - Simple language, analogies, examples resonated
  - Conceptual understanding over tool training
  - Integrated ethics throughout valued
- **Interactive elements:**
  - Hands-on activities (Teachable Machine)
  - Facilitated discussions
  - Group projects (hackathon)
- **Interdisciplinary composition:**
  - 16+ disciplines represented
  - Rich discussions around domain-specific applications
  - Cross-pollination of ideas
- **Flexible delivery:**
  - Multiple format options (in-person evening, online morning)
  - Recorded sessions for asynchronous learning
- **Community building:**
  - AI Society hub model
  - Continued engagement beyond workshops
  - Progression pathways to advanced content

**B. Addressing Challenges**
- **Heterogeneous skill levels:**
  - Reflects success in reaching diverse audience
  - Trade-off: breadth vs depth
  - Future: Differentiated instruction tracks
- **Capacity planning:**
  - Initial underestimation shows democratization success
  - Quick adaptation (39→100) demonstrates institutional support
- **Session duration:**
  - 1-hour constraint due to scheduling
  - Future: Consider 90-minute or 2-hour sessions
- **Retention patterns:**
  - Expected drop-off over multi-week series
  - Workshop 6 low attendance: timing gap (Feb → April), end-of-term conflicts
  - Online attendance decline: preference for in-person interaction

**C. Contribution to EDI in Engineering Education**
- **Equity:** Free access, no prerequisites
- **Diversity:** 16+ disciplines, undergraduate through postgraduate
- **Inclusion:** Simple language, multiple formats, theoretical approach accessible to all
- **Scalability:** Open-source materials, replicable model

**D. Implications for AI Education**
- **Beyond computer science departments:**
  - Demonstrates viability of interdisciplinary approach
  - Non-specialists can engage meaningfully with AI concepts
- **Importance of demystification:**
  - Addresses public concerns (job losses, AGI)
  - Builds informed citizenry
- **Community as infrastructure:**
  - AI Society hub model effective
  - Sustained engagement through consultations, advanced talks

### VII. RECOMMENDATIONS (~1 page)

**A. For Institutions Implementing Similar Programs**
- **Differentiated instruction pathways:**
  - Beginner track: Pure theory, no coding
  - Intermediate track: Mix of theory and hands-on
  - Advanced track: Deep technical implementations
- **Prerequisite guidance system:**
  - Self-assessment tools
  - Recommended background materials
- **Modular content design:**
  - Customizable for specific disciplinary contexts
  - Discipline-specific examples and case studies
- **Longer session durations:**
  - 90-120 minutes optimal
  - Balance lecture, activity, discussion
- **Capacity planning:**
  - Overestimate demand for free, accessible programs
  - Ensure scalable logistics
- **Hybrid delivery best practices:**
  - Maintain interactive elements
  - Dedicated online facilitator
  - Breakout rooms for discussions

**B. For Future Iterations**
- **Advanced follow-up series** for interested participants
- **Discipline-specific workshops** (AI in Healthcare, AI in Law, etc.)
- **Longer hackathon** (half-day or full-day)
- **Earlier scheduling** of showcase to maintain momentum
- **Enhanced online engagement** strategies (polls, collaborative tools)
- **Formalized consultation office hours**
- **Pre- and post-workshop assessments** for learning outcome measurement

**C. For Broader AI Education Community**
- **Open-source materials sharing** (GitHub)
- **Replication studies** at other institutions
- **Adaptation to secondary education** contexts
- **Collaboration networks** among interdisciplinary AI educators

### VIII. LIMITATIONS (~0.5 pages)
- **Single institution study:**
  - University of Leeds specific context
  - Generalizability considerations
- **Self-selection bias:**
  - Participants inherently motivated
  - May not represent broader student population
- **Self-reported data:**
  - Satisfaction vs actual learning outcomes
  - No pre-post knowledge assessments
- **Limited long-term tracking:**
  - Post-workshop impact documented informally
  - Systematic follow-up needed
- **Incomplete feedback data:**
  - Only Workshops 1 and 2 formal surveys
  - Workshops 3-6 feedback not systematically collected
- **Attendance vs registration:**
  - Ticket sales ≠ actual attendance
  - No-show rates not documented

### IX. CONCLUSION (~0.5 pages)
- **Summary of contribution:**
  - Demonstrated systematic workshop approach can democratize AI literacy
  - 343 participants, 16+ disciplines, 93.8% satisfaction
  - Theoretical pedagogy effective for non-technical audiences
- **Significance for EDI:**
  - Free access, inclusive pedagogy address equity gaps
  - Model for inclusive engineering education
- **Scalability:**
  - Open-source materials enable replication
  - Framework adaptable beyond higher education
- **Broader impact:**
  - Informed citizenry in AI-driven future
  - Cross-disciplinary innovation potential
  - Challenge to paradigm that AI education must remain in technical departments
- **Future directions:**
  - Replication studies
  - Long-term outcome tracking
  - Adaptation to diverse contexts

### X. ACKNOWLEDGMENTS
- AI Society organizing team
- University of Leeds support
- All 343 participants
- Workshop facilitators and guest speakers

### REFERENCES
- [1] GitHub repository (already formatted)
- [Additional references to be identified during literature review]

---

## Detailed Task Breakdown

### PHASE 1: Data Organization & Analysis
**Priority: HIGH | Timeline: Week 1**

#### Task 1.1: Parse Feedback Excel File
- [ ] Open feedback.xlsx in Excel or LibreOffice
- [ ] Export Sheet 1 (Form Responses 3 - Workshop 2) to CSV
  - Filename: `workshop2_feedback.csv`
  - Delimiter: Test comma, semicolon, or pipe (|) based on content
  - Handle punctuation in qualitative responses
- [ ] Export Sheet 2 (Form Responses 2 - External attendees) to CSV
  - Filename: `external_feedback.csv`
  - Same delimiter strategy
- [ ] Export Sheet 3 (Form Responses 1 - Workshop 1) to CSV
  - Filename: `workshop1_feedback.csv`
  - Same delimiter strategy
- [ ] Document column structure for each sheet
- [ ] Verify data integrity (row counts, completeness)

**Deliverables:** 3 CSV files + data structure documentation

#### Task 1.2: Analyze Registration Data
- [ ] Parse tickets.csv
- [ ] Calculate total registrations by workshop
- [ ] Calculate in-person vs online breakdown
- [ ] Identify peak attendance workshop
- [ ] Calculate average attendance
- [ ] Analyze drop-off patterns
- [ ] Document no-show considerations (if data available)

**Deliverables:** Registration statistics summary document

#### Task 1.3: Qualitative Feedback Analysis
- [ ] Extract all "What did you enjoy most?" responses
  - Categorize into themes
  - Count frequency of each theme
  - Select representative quotes (3-5 per theme)
- [ ] Extract all "What would you like to learn more about?" responses
  - Categorize topics (NLP, Computer Vision, Healthcare, Ethics, etc.)
  - Count frequency
  - Identify top 5-7 topics
- [ ] Extract all "Suggestions for improvement" responses
  - Categorize (session length, content level, logistics, etc.)
  - Identify constructive patterns
  - Note contradictory requests (more coding vs theory-only)
- [ ] Compare Workshop 1 vs Workshop 2 feedback
  - Identify improvements made
  - Note persistent challenges

**Deliverables:** Coded feedback themes document with quotes

#### Task 1.4: Demographics Analysis
- [ ] Extract all "Background" responses from feedback
- [ ] Categorize by:
  - Study level (Undergraduate, Postgraduate, PhD, Other)
  - Discipline category (STEM, Medicine, Social Sciences, Humanities, Business)
  - Specific programs
- [ ] Count participants per category
- [ ] Calculate percentages
- [ ] Create summary statistics

**Deliverables:** Demographics summary table

### PHASE 2: Visualization Creation
**Priority: HIGH | Timeline: Week 2**

#### Task 2.1: Create Figure 1 - Workshop Attendance Distribution
- [ ] Tool selection: Python (matplotlib/seaborn), R (ggplot2), or MATLAB
- [ ] Data: From tickets.csv analysis
- [ ] Chart type: Grouped bar chart
  - X-axis: Workshop 1-6
  - Y-axis: Number of registrations
  - Groups: In-person (dark gray), Online (light gray)
- [ ] Format for IEEE:
  - Grayscale compatible
  - Clear axis labels (8pt Times New Roman)
  - Proper legend
  - Export as EPS or PDF
- [ ] Draft caption: "Workshop attendance distribution showing in-person and online registrations across the five-session series. Workshop 2 achieved peak participation with 81 total registrations."

**Deliverable:** figure1_attendance.eps/pdf

#### Task 2.2: Create Figure 2 - Participant Discipline Distribution
- [ ] Data: From demographics analysis
- [ ] Chart type: Horizontal bar chart or pie chart
  - Categories: 16+ disciplines grouped into 5-6 major categories
  - Show diversity of representation
- [ ] IEEE formatting
  - Grayscale patterns if pie chart
  - Clear labels
  - Export EPS/PDF
- [ ] Draft caption: "Distribution of participants across 16+ academic disciplines, demonstrating the interdisciplinary reach of the workshop series beyond computer science."

**Deliverable:** figure2_disciplines.eps/pdf

#### Task 2.3: Create Figure 3 - Satisfaction Ratings
- [ ] Data: 93.8% rated 4-5/5 (from abstract)
- [ ] Chart type: Stacked bar or simple bar
  - Show 5-point scale distribution
  - Highlight 4-5 portion (93.8%)
- [ ] If data available: Compare Workshop 1 vs Workshop 2
- [ ] IEEE formatting
- [ ] Draft caption: "Participant satisfaction ratings showing 93.8% rated workshop quality as 4 or 5 on a five-point scale."

**Deliverable:** figure3_satisfaction.eps/pdf

#### Task 2.4: Create Figure 4 - Learning Interest Topics
- [ ] Data: From qualitative feedback analysis
- [ ] Chart type: Horizontal bar chart showing topic frequency
  - Topics: NLP, Computer Vision, Healthcare Applications, Deep Learning, Ethics, etc.
  - Sorted by frequency
- [ ] IEEE formatting
- [ ] Draft caption: "Topics participants expressed interest in learning more about, with Natural Language Processing, Computer Vision, and AI in Healthcare emerging as top areas."

**Deliverable:** figure4_interests.eps/pdf

#### Task 2.5: Create Table I - Workshop Logistics Summary
- [ ] Data: From Notes.md
- [ ] LaTeX table format
- [ ] Columns:
  - Workshop # & Title
  - In-Person Date/Time
  - Online Date/Time
  - Venue
  - Registrations
- [ ] Format using IEEEtran table style
- [ ] Caption: "Workshop series structure showing bi-weekly schedule with alternating in-person and online sessions, culminating in a hybrid showcase event."

**Deliverable:** table1_logistics.tex

#### Task 2.6: Create Table II - Participant Background Summary
- [ ] Data: From demographics analysis
- [ ] LaTeX table format
- [ ] Categories:
  - Undergraduate (by year and discipline)
  - Postgraduate (by program)
  - PhD/Research
  - Other
- [ ] Show counts or percentages
- [ ] Caption: "Diversity of participant backgrounds across study levels and academic disciplines."

**Deliverable:** table2_backgrounds.tex

#### Task 2.7: Create Table III - Feedback Themes Summary
- [ ] Data: From qualitative analysis
- [ ] LaTeX table format
- [ ] Rows: Themes (Enjoyed Most, Learning Requests, Suggestions)
- [ ] Columns: Workshop 1, Workshop 2, Combined
- [ ] Include representative quotes
- [ ] Caption: "Summary of qualitative feedback themes from post-workshop surveys."

**Deliverable:** table3_feedback.tex

### PHASE 3: Literature Review
**Priority: MEDIUM | Timeline: Week 3**

#### Task 3.1: Search for Related Work
- [ ] AI education for non-specialists in higher education
  - Search: Google Scholar, IEEE Xplore, ACM Digital Library
  - Keywords: "AI education", "non-technical students", "interdisciplinary AI"
  - Target: 5-7 references
- [ ] Interdisciplinary STEM/engineering education
  - Keywords: "interdisciplinary engineering education", "STEM outreach"
  - Target: 3-5 references
- [ ] EDI in engineering education
  - Keywords: "equity diversity inclusion engineering", "accessible STEM education"
  - Target: 3-5 references
- [ ] Workshop-based learning pedagogies
  - Keywords: "workshop-based learning", "informal STEM education"
  - Target: 2-3 references
- [ ] Hybrid/online learning effectiveness
  - Keywords: "hybrid learning", "online STEM education"
  - Target: 2-3 references

**Target:** 15-20 total references

#### Task 3.2: Create Annotated Bibliography
- [ ] For each reference, note:
  - Full citation (IEEE format)
  - Key findings
  - Relevance to our work
  - How our work differs/extends
- [ ] Identify gaps in literature our work addresses

**Deliverable:** annotated_bibliography.md

#### Task 3.3: Create .bib File
- [ ] Format all references in BibTeX
- [ ] Use IEEE citation style
- [ ] Include GitHub repository reference
- [ ] Verify all required fields present

**Deliverable:** references.bib

### PHASE 4: Draft Writing
**Priority: HIGH | Timeline: Weeks 4-6**

#### Task 4.1: Write Introduction (~2 pages)
- [ ] Opening hook: AI literacy gap
- [ ] Problem statement: Equity issues in AI education
- [ ] Context: AI Society re-founding, 300+ members, strategic decision
- [ ] Motivation: Demystify AI, address public concerns
- [ ] Research questions
- [ ] Paper structure overview
- [ ] Insert relevant citations from literature review
- [ ] Draft in LaTeX or plain text (to be transferred)

**Deliverable:** introduction_draft.tex

#### Task 4.2: Write Background & Related Work (~1.5 pages)
- [ ] AI education landscape subsection
- [ ] Interdisciplinary AI education challenges subsection
- [ ] EDI in engineering education subsection
- [ ] Workshop-based learning subsection
- [ ] Gap analysis: What our work contributes
- [ ] Insert 10-12 citations

**Deliverable:** background_draft.tex

#### Task 4.3: Write Methodology (~2 pages)
- [ ] Pedagogical Design Philosophy subsection
  - Theoretical vs tool-specific rationale
  - Simple language approach
  - Discussion facilitation
- [ ] Workshop Design subsection
  - Five-session structure
  - Progressive curriculum
  - Bi-weekly schedule
- [ ] Participant Recruitment subsection
  - Target audience
  - Channels used
  - Free access emphasis
- [ ] Data Collection Methods subsection
  - Surveys
  - Registration data
  - Qualitative feedback

**Deliverable:** methodology_draft.tex

#### Task 4.4: Write Implementation (~1.5 pages)
- [ ] Curriculum Content subsection
  - Workshop 1-6 descriptions
  - Learning objectives each
- [ ] Delivery Logistics subsection
  - Venue details
  - 39→100 capacity upgrade story
  - Format options (in-person evening, online morning)
  - Resources (recordings, GitHub)
- [ ] Post-Workshop Support subsection
  - Consultation service
  - 5 collaborative projects (list disciplines)
  - Regular consultations
  - Progression to advanced talks

**Deliverable:** implementation_draft.tex

#### Task 4.5: Write Results (~2.5 pages)
- [ ] Participation Metrics subsection
  - 343 total registrations
  - 291 in-person, 52 online
  - Distribution across workshops
  - 16+ disciplines
  - Reference Figure 1, Figure 2, Table I, Table II
- [ ] Satisfaction & Engagement subsection
  - 93.8% satisfaction
  - Positive feedback themes
  - Reference Figure 3, quotes
- [ ] Learning Outcomes subsection
  - Interest in advanced topics
  - Reference Figure 4
- [ ] Post-Workshop Impact subsection
  - 5 projects
  - Sustained engagement
  - Progression to advanced content
- [ ] Challenges Identified subsection
  - Heterogeneous needs
  - Session length
  - Logistics
  - Retention
  - Reference Table III

**Deliverable:** results_draft.tex

#### Task 4.6: Write Discussion (~2 pages)
- [ ] Success Factors subsection
  - Financial barriers removed
  - Pedagogical approach
  - Interactive elements
  - Interdisciplinary composition
  - Flexible delivery
  - Community building
- [ ] Addressing Challenges subsection
  - Heterogeneous skill levels as success indicator
  - Capacity planning learning
  - Session duration trade-offs
  - Retention patterns analysis
- [ ] Contribution to EDI subsection
  - Equity, diversity, inclusion specific points
- [ ] Implications for AI Education subsection
  - Beyond CS departments
  - Demystification importance
  - Community as infrastructure

**Deliverable:** discussion_draft.tex

#### Task 4.7: Write Recommendations (~1 page)
- [ ] For Institutions subsection
  - Differentiated pathways
  - Prerequisite guidance
  - Modular content
  - Session duration
  - Capacity planning
  - Hybrid best practices
- [ ] For Future Iterations subsection
  - Advanced follow-up series
  - Discipline-specific workshops
  - Longer hackathon
  - Earlier showcase
  - Enhanced online engagement
  - Formalized consultations
  - Pre-post assessments
- [ ] For Broader Community subsection
  - Open-source sharing
  - Replication studies
  - Secondary education adaptation
  - Collaboration networks

**Deliverable:** recommendations_draft.tex

#### Task 4.8: Write Limitations & Conclusion (~1 page total)
- [ ] Limitations subsection (0.5 pages)
  - Single institution
  - Self-selection bias
  - Self-reported data
  - Limited long-term tracking
  - Incomplete feedback data
  - Attendance vs registration gap
- [ ] Conclusion subsection (0.5 pages)
  - Summary of contribution
  - Significance for EDI
  - Scalability
  - Broader impact
  - Future directions

**Deliverable:** limitations_conclusion_draft.tex

#### Task 4.9: Write Abstract & Keywords
- [ ] Use structured abstract from comments as base
- [ ] Sections: Context, Purpose, Approach, Outcomes, Conclusions, References
- [ ] Ensure NO math, symbols, or citations in abstract body
- [ ] Verify EDUCON format compliance
- [ ] Keywords: artificial intelligence education, interdisciplinary learning, non-specialist AI literacy
- [ ] Topic: Equity, Diversity, and Inclusion (EDI) in Engineering Education

**Deliverable:** abstract_keywords.tex

#### Task 4.10: Draft Title & Authors
- [ ] Title: Use current or refine
  - "Reflections from a Free Workshop Series Teaching Artificial Intelligence to Non-Specialists"
  - Verify capitalization rules
- [ ] Author block:
  - Name: Omar Choudhry
  - Affiliation: School of Computer Science, University of Leeds
  - City: Leeds, United Kingdom
  - Email: O.Choudhry@leeds.ac.uk
  - ORCID: 0000-0003-4434-3550
  - Co-authors if applicable

**Deliverable:** title_authors.tex

### PHASE 5: LaTeX Formatting & Integration
**Priority: HIGH | Timeline: Week 7**

#### Task 5.1: Set Up Document Structure
- [ ] Open conference_101719.tex
- [ ] Keep preamble and document class
- [ ] Remove all template content (lines 90-308)
- [ ] Set up section structure skeleton
- [ ] Verify IEEEtran.cls is in directory

**Deliverable:** Cleaned template ready for content

#### Task 5.2: Insert Title, Authors, Abstract, Keywords
- [ ] Copy title from draft
- [ ] Format author block using \IEEEauthorblockN and \IEEEauthorblockA
- [ ] Insert structured abstract in \begin{abstract}...\end{abstract}
- [ ] Insert keywords in \begin{IEEEkeywords}...\end{IEEEkeywords}
- [ ] Compile to check formatting

**Deliverable:** Front matter formatted

#### Task 5.3: Insert Introduction Section
- [ ] Copy introduction draft
- [ ] Format as \section{Introduction}
- [ ] Add citations using \cite{}
- [ ] Verify paragraph breaks
- [ ] Compile and check

**Deliverable:** Introduction integrated

#### Task 5.4: Insert Background Section
- [ ] Copy background draft
- [ ] Format as \section{Background and Related Work}
- [ ] Add subsections if needed (\subsection{})
- [ ] Insert citations
- [ ] Compile and check

**Deliverable:** Background integrated

#### Task 5.5: Insert Methodology Section
- [ ] Copy methodology draft
- [ ] Format as \section{Methodology}
- [ ] Add subsections (Pedagogical Design, Workshop Design, etc.)
- [ ] Insert citations
- [ ] Compile and check

**Deliverable:** Methodology integrated

#### Task 5.6: Insert Implementation Section
- [ ] Copy implementation draft
- [ ] Format as \section{Implementation}
- [ ] Add subsections (Curriculum Content, Delivery Logistics, etc.)
- [ ] Insert citations
- [ ] Compile and check

**Deliverable:** Implementation integrated

#### Task 5.7: Insert Results Section with Figures & Tables
- [ ] Copy results draft
- [ ] Format as \section{Results}
- [ ] Add subsections
- [ ] Insert Figure 1:
  ```latex
  \begin{figure}[htbp]
  \centering
  \includegraphics[width=0.48\textwidth]{figure1_attendance}
  \caption{Caption text here.}
  \label{fig:attendance}
  \end{figure}
  ```
- [ ] Insert Figure 2, 3, 4 similarly
- [ ] Insert Table I:
  ```latex
  \begin{table}[htbp]
  \caption{Caption text here.}
  \label{tab:logistics}
  \centering
  \begin{tabular}{...}
  ...
  \end{tabular}
  \end{table}
  ```
- [ ] Insert Table II, III similarly
- [ ] Reference figures/tables in text using \ref{}
- [ ] Compile and check placement

**Deliverable:** Results with visualizations integrated

#### Task 5.8: Insert Discussion Section
- [ ] Copy discussion draft
- [ ] Format as \section{Discussion}
- [ ] Add subsections
- [ ] Insert citations
- [ ] Compile and check

**Deliverable:** Discussion integrated

#### Task 5.9: Insert Recommendations Section
- [ ] Copy recommendations draft
- [ ] Format as \section{Recommendations}
- [ ] Add subsections
- [ ] Compile and check

**Deliverable:** Recommendations integrated

#### Task 5.10: Insert Limitations Section
- [ ] Copy limitations draft
- [ ] Format as \section{Limitations}
- [ ] Could be subsection under Discussion if space tight
- [ ] Compile and check

**Deliverable:** Limitations integrated

#### Task 5.11: Insert Conclusion Section
- [ ] Copy conclusion draft
- [ ] Format as \section{Conclusion}
- [ ] Compile and check

**Deliverable:** Conclusion integrated

#### Task 5.12: Add Acknowledgments
- [ ] Use \section*{Acknowledgment} (note: no 's' in IEEE style)
- [ ] Thank AI Society team, university, participants
- [ ] Compile and check

**Deliverable:** Acknowledgments added

#### Task 5.13: Format References
- [ ] Create references.bib file
- [ ] Add all references in BibTeX format
- [ ] Include GitHub repository reference [1]
- [ ] Add to LaTeX:
  ```latex
  \bibliographystyle{IEEEtran}
  \bibliography{references}
  ```
- [ ] Compile sequence:
  - pdflatex conference_101719
  - bibtex conference_101719
  - pdflatex conference_101719
  - pdflatex conference_101719
- [ ] Verify citation numbers sequential
- [ ] Check all \cite{} commands work

**Deliverable:** Complete references formatted

#### Task 5.14: Final Formatting
- [ ] Remove red template warning text (lines 306-307)
- [ ] Check two-column format throughout
- [ ] Manually balance columns on last page:
  - Add \vfill or \columnbreak if needed
- [ ] Verify figure/table numbering
- [ ] Check page limit compliance
- [ ] Verify no orphan headings
- [ ] Check line breaks and hyphenation
- [ ] Ensure consistent font usage

**Deliverable:** Fully formatted document

### PHASE 6: Review & Refinement
**Priority: HIGH | Timeline: Week 8**

#### Task 6.1: Proofread Content
- [ ] Read entire paper carefully
- [ ] Check grammar and spelling
- [ ] Verify sentence clarity
- [ ] Check paragraph flow and transitions
- [ ] Ensure consistent terminology
- [ ] Verify all acronyms defined on first use
- [ ] Check for repetition

**Deliverable:** Proofread content

#### Task 6.2: Verify Data Accuracy
- [ ] Check all numbers against source data
  - 343 registrations
  - 291 in-person, 52 online
  - 93.8% satisfaction
  - 16+ disciplines
  - 300+ AI Society members
  - 5 collaborative projects
  - Workshop attendance figures
- [ ] Verify figure/table data matches text
- [ ] Check percentages add to 100%
- [ ] Verify dates and times in Table I

**Deliverable:** Data accuracy verified

#### Task 6.3: Check IEEE EDUCON Compliance
- [ ] Abstract structure: Context, Purpose, Approach, Outcomes, Conclusions, References
- [ ] Abstract length: Appropriate (not too long)
- [ ] No math/symbols/citations in abstract body (except References section)
- [ ] Keywords included
- [ ] Topic classification: EDI in Engineering Education
- [ ] Page limit: Check conference requirements
- [ ] Two-column format maintained
- [ ] No \thanks, \IEEEPARstart, or biographies

**Deliverable:** EDUCON compliance checklist completed

#### Task 6.4: Verify Figures & Tables
- [ ] All figures referenced in text
- [ ] All tables referenced in text
- [ ] Figure captions below figures
- [ ] Table captions above tables
- [ ] Numbering sequential (Fig. 1, Fig. 2, etc.)
- [ ] Labels readable at publication size
- [ ] Grayscale compatible
- [ ] EPS or PDF format
- [ ] Proper citation in text ("Fig.~\ref{fig:attendance}")

**Deliverable:** Figures/tables checklist completed

#### Task 6.5: Verify Citations & References
- [ ] All citations have bibliography entries
- [ ] All bibliography entries cited in text
- [ ] Citation numbering sequential [1], [2], [3]...
- [ ] IEEE format correct
- [ ] GitHub repository properly cited
- [ ] No missing citations (check for [?] in PDF)
- [ ] Punctuation follows brackets correctly

**Deliverable:** Citations/references verified

#### Task 6.6: Check for Common LaTeX Issues
- [ ] No overfull/underfull hbox warnings (or minimal)
- [ ] No missing references
- [ ] No undefined citations
- [ ] All figures/tables found
- [ ] Proper use of ~ for non-breaking spaces (Fig.~1, Section~II)
- [ ] Proper use of math mode where needed
- [ ] Quotes: `` and '' not " "
- [ ] Dashes: - (hyphen), -- (en-dash), --- (em-dash)

**Deliverable:** LaTeX quality check completed

#### Task 6.7: Peer Review (if possible)
- [ ] Share with colleague or advisor
- [ ] Request feedback on:
  - Clarity of argument
  - Data presentation
  - Significance of contribution
  - Writing quality
  - Formatting
- [ ] Incorporate feedback

**Deliverable:** Peer feedback incorporated

#### Task 6.8: Final Read-Through
- [ ] Print PDF or read on different device
- [ ] Read from reader's perspective
- [ ] Check introduction hooks reader
- [ ] Verify conclusion summarizes effectively
- [ ] Ensure figures/tables add value
- [ ] Check abstract accurately represents paper
- [ ] Verify logical flow section to section

**Deliverable:** Final quality check completed

### PHASE 7: Submission Preparation
**Priority: HIGH | Timeline: Week 9**

#### Task 7.1: Generate Final PDF
- [ ] Clean compile:
  - Delete .aux, .bbl, .blg, .log files
  - Fresh compile sequence (pdflatex, bibtex, pdflatex, pdflatex)
- [ ] Verify PDF generates without errors
- [ ] Check PDF opens correctly
- [ ] Verify all links work (if any)

**Deliverable:** conference_101719.pdf

#### Task 7.2: PDF Quality Check
- [ ] Verify page size (US Letter)
- [ ] Check margins correct
- [ ] Verify fonts embedded
  - Properties → Fonts → all fonts embedded
- [ ] Check no unexpected colors (should be grayscale)
- [ ] Verify figures display correctly
- [ ] Check no cropping issues
- [ ] Print test page to verify appearance

**Deliverable:** PDF quality verified

#### Task 7.3: Prepare Supplementary Materials (if allowed)
- [ ] Check if EDUCON allows supplementary materials
- [ ] If yes, prepare:
  - Link to GitHub repository
  - Workshop materials preview
  - Additional data tables if needed
- [ ] If no, ensure GitHub link prominent in paper

**Deliverable:** Supplementary materials ready (if applicable)

#### Task 7.4: Write Cover Letter (if required)
- [ ] Check submission requirements
- [ ] If cover letter needed:
  - Introduce paper topic
  - Explain significance
  - Highlight contribution to EDI
  - Mention 343 participants, 93.8% satisfaction
  - Note open-source materials
- [ ] Save as PDF

**Deliverable:** cover_letter.pdf (if required)

#### Task 7.5: Complete Submission Form
- [ ] Locate IEEE EDUCON submission portal
- [ ] Create account if needed
- [ ] Fill in all required fields:
  - Title
  - Authors and affiliations
  - Abstract
  - Keywords
  - Topic area: EDI in Engineering Education
  - Contact information
- [ ] Upload PDF
- [ ] Upload supplementary materials if allowed
- [ ] Double-check all entries

**Deliverable:** Submission form completed

#### Task 7.6: Final Checklist Review
- [ ] Paper follows IEEE EDUCON format ✓
- [ ] Abstract follows structured format ✓
- [ ] Keywords included ✓
- [ ] References formatted correctly ✓
- [ ] Figures/tables numbered and captioned ✓
- [ ] Page limit met ✓
- [ ] No template text remaining ✓
- [ ] PDF quality verified ✓
- [ ] All authors approved ✓
- [ ] Submission form complete ✓

**Deliverable:** Final checklist confirmed

#### Task 7.7: Submit
- [ ] Review submission one last time
- [ ] Click submit
- [ ] Save confirmation email
- [ ] Note submission ID
- [ ] Save copy of submitted PDF
- [ ] Backup all source files

**Deliverable:** Paper submitted!

---

## Timeline Summary

| Week | Phase | Key Deliverables |
|------|-------|------------------|
| 1 | Data Organization | CSV files, statistics, demographics, feedback themes |
| 2 | Visualizations | 4 figures, 3 tables (EPS/PDF + LaTeX) |
| 3 | Literature Review | 15-20 references, .bib file, annotated bibliography |
| 4 | Draft Writing | Introduction, Background, Methodology drafts |
| 5 | Draft Writing | Implementation, Results drafts |
| 6 | Draft Writing | Discussion, Recommendations, Limitations, Conclusion, Abstract |
| 7 | LaTeX Integration | Full paper formatted in conference_101719.tex |
| 8 | Review & Refinement | Proofread, verified, peer-reviewed |
| 9 | Submission Prep | Final PDF, submission form, submitted |

**Total Timeline: 9 weeks**

---

## Success Metrics

1. **Data Completeness:**
   - All 3 feedback sheets parsed ✓
   - Registration data analyzed ✓
   - Demographics documented ✓
   - Feedback themes categorized ✓

2. **Visualization Quality:**
   - 4 figures IEEE-compliant ✓
   - 3 tables properly formatted ✓
   - All grayscale compatible ✓
   - Clear, readable labels ✓

3. **Writing Quality:**
   - Clear narrative arc ✓
   - All sections complete ✓
   - Proper citations (15-20) ✓
   - Compelling introduction and conclusion ✓

4. **Technical Quality:**
   - Compiles without errors ✓
   - IEEE format compliance ✓
   - PDF professional quality ✓
   - All references working ✓

5. **Submission Success:**
   - Submitted by deadline ✓
   - All requirements met ✓
   - Confirmation received ✓

---

## Tools & Resources

### Software Needed
- **LaTeX Distribution:** TeXLive, MikTeX, or Overleaf
- **Reference Manager:** BibTeX, Zotero, or Mendeley
- **Data Analysis:** Python (pandas), R, or Excel
- **Visualization:** Python (matplotlib/seaborn), R (ggplot2), MATLAB, or Excel
- **Graphics Conversion:** Inkscape or Adobe Illustrator (for EPS/PDF)
- **PDF Viewer:** Adobe Reader or equivalent

### Files to Create
1. `plan.md` - This document
2. `workshop1_feedback.csv` - Workshop 1 feedback data
3. `workshop2_feedback.csv` - Workshop 2 feedback data
4. `external_feedback.csv` - External attendees feedback
5. `registration_stats.md` - Registration analysis summary
6. `feedback_themes.md` - Qualitative analysis with quotes
7. `demographics_summary.md` - Participant background analysis
8. `figure1_attendance.eps/pdf` - Attendance distribution chart
9. `figure2_disciplines.eps/pdf` - Discipline distribution chart
10. `figure3_satisfaction.eps/pdf` - Satisfaction ratings chart
11. `figure4_interests.eps/pdf` - Learning interests chart
12. `annotated_bibliography.md` - Literature review notes
13. `references.bib` - BibTeX references file
14. `introduction_draft.tex` - Introduction section draft
15. `background_draft.tex` - Background section draft
16. `methodology_draft.tex` - Methodology section draft
17. `implementation_draft.tex` - Implementation section draft
18. `results_draft.tex` - Results section draft
19. `discussion_draft.tex` - Discussion section draft
20. `recommendations_draft.tex` - Recommendations section draft
21. `limitations_conclusion_draft.tex` - Limitations and conclusion draft
22. `abstract_keywords.tex` - Abstract and keywords draft
23. `title_authors.tex` - Title and author block draft
24. `conference_101719.tex` - Final formatted paper (update existing)
25. `conference_101719.pdf` - Final PDF output

### Key References
- IEEEtran_HOWTO.pdf (already in directory)
- IEEE EDUCON submission guidelines (to be checked online)
- IEEEtran.cls (already in directory)

---

## Notes & Reminders

1. **Only One Reference:** GitHub repository already formatted - do not add fabricated references. Will need to search for real references during Phase 3.

2. **Structured Abstract:** Already drafted in comments (lines 5-14), follows EDUCON requirements with sections: Context, Purpose/Goal, Approach, Outcomes, Conclusions, References.

3. **Long Abstract:** 343-word abstract in comments (lines 1-3) is too long for final paper but useful as comprehensive summary. Will need to condense for final version.

4. **Fifth Project:** Identify fifth collaborative project discipline when parsing detailed feedback data.

5. **Actual vs Registered Attendance:** tickets.csv shows registrations, not actual attendance. Note this limitation in paper.

6. **Workshops 3-6 Feedback:** Only formal surveys for Workshops 1 and 2. Note as limitation.

7. **External Attendees Sheet:** Form Responses 2 for non-Leeds email addresses who used alternate registration - may provide insights on broader interest.

8. **Capacity Numbers:** 39 (initial) → 100 (upgraded). Emphasize as evidence of democratization success.

9. **Delimiter Strategy:** Test comma first, then semicolon, then pipe (|) for CSV exports. Qualitative feedback may contain commas and semicolons.

10. **IEEE Style Notes:**
    - "Acknowledgment" not "Acknowledgements"
    - Fig.~\ref{} not Fig. \ref{} (non-breaking space)
    - \cite{} after punctuation: "text \cite{b1}."
    - Define acronyms: "Artificial Intelligence (AI)"

---

## Risk Mitigation

| Risk | Mitigation Strategy |
|------|---------------------|
| Feedback Excel corruption | Back up immediately, export to CSV ASAP |
| Page limit exceeded | Prioritize essential content, move details to GitHub |
| Missing attendance data | Use registrations with limitation noted |
| Insufficient references | Search Phase 3, allow 1 week for acquisition |
| LaTeX compilation errors | Start integration early (Week 7), test incrementally |
| Figures not IEEE-compliant | Create sample early, verify grayscale/labels |
| Missed submission deadline | Build in 1-week buffer, set internal deadline Week 8 |
| Data analysis delays | Parallel tasks where possible (writing while visualizing) |

---

## Questions to Resolve

1. **Co-authors:** Are there co-authors? ✓ Single author: Omar Choudhry
2. **Fifth project:** What was the fifth collaborative project discipline?
3. **Actual attendance:** Do we have actual attendance counts vs registrations?
4. **Workshop 3-6 feedback:** Is there any informal feedback from later workshops?
5. **Submission deadline:** When is IEEE EDUCON 2026 submission deadline?
6. **Page limit:** What is the exact page limit for EDUCON papers?
7. **Copyright:** Any copyright transfer forms needed?
8. **Supplementary materials:** Does EDUCON allow supplementary materials/appendices?

## Author Information

**Omar Choudhry**
- Affiliation: School of Computer Science, University of Leeds
- Location: Leeds, United Kingdom
- Email: O.Choudhry@leeds.ac.uk
- ORCID: 0000-0003-4434-3550

---

## Final Notes

This plan provides a comprehensive roadmap for developing a high-quality IEEE EDUCON 2026 conference paper. The paper tells a compelling story of democratizing AI education through systematic, accessible workshop design, with strong quantitative evidence (343 participants, 93.8% satisfaction) and rich qualitative insights.

Key strengths to emphasize:
- **Scale:** 343 participants, 16+ disciplines
- **Satisfaction:** 93.8% rated 4-5/5
- **Impact:** 5 collaborative projects, sustained engagement
- **Innovation:** Theoretical pedagogy for accessibility
- **Replicability:** Open-source materials on GitHub
- **EDI Contribution:** Free access, inclusive design, diverse participation

The systematic task breakdown ensures thorough execution from data analysis through final submission. The 9-week timeline is aggressive but achievable with focused effort.

**Next immediate steps:**
1. ✅ Review this plan
2. ✅ Resolve outstanding questions (co-authors, deadline, etc.)
3. ✅ Begin Phase 1: Parse feedback.xlsx into CSV files
4. ✅ Set up project management (checklist, deadlines)
5. ✅ GO!

Good luck with the paper! This work represents an important contribution to making AI education more equitable and accessible.