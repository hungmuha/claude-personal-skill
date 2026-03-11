---
name: resume-update
description: Tailors resumes for job applications by analyzing job postings, scoring fit, identifying gaps, and generating targeted .docx resumes. Use when the user shares a job posting, asks to update or tailor a resume, wants a resume match score, asks about job fit, or wants to apply for a job.
allowed-tools: [Read, Write, Bash, WebFetch, Glob, AskUserQuestion]
---

# Resume Update

Automates the full resume-tailoring workflow: read base resume, fetch job posting, score fit, identify gaps, ask targeted questions, and generate a formatted `.docx` resume.

## 7-Phase Workflow

### Phase 1 - Prerequisites Check

Before anything else, verify tooling is available:

```bash
python3 -c "import docx" 2>/dev/null
```

- If python-docx is missing, install it: `pip3 install python-docx`
- If pip install fails, check for pandoc: `which pandoc`
- If pandoc is missing, install it: `brew install pandoc`
- **Do not proceed** without at least one method (python-docx or pandoc) available

### Phase 2 - Read Base Resume

Read the base resume file:

```
~/Documents/Resume/Hung_Muhamath_Resume_2026.docx
```

- Use the Read tool to open the `.docx` file
- Extract and identify these sections: contact info, professional summary, work experience (company, title, dates, bullets), technical skills, education, certifications, projects
- If the file is not found, use Glob to list files in `~/Documents/Resume/` and ask the user which file to use

### Phase 3 - Fetch & Parse Job Posting

The user will provide a job posting URL or pasted text.

**If URL is provided:**
- Use WebFetch to retrieve the page content
- If WebFetch fails (login wall, JS-heavy site, empty content), ask the user to paste the job posting text instead

**Extract from the posting:**
- Company name
- Job title (full)
- Short position name (e.g., "Sr. Software Engineer" from "Senior Software Engineer II - Platform Team")
- Required skills and technologies
- Preferred/nice-to-have skills
- Years of experience required
- Education requirements
- Key responsibilities
- Location and work model (remote/hybrid/onsite)
- ATS keywords (repeated terms, exact phrases from requirements)

**If the posting contains multiple roles or is ambiguous**, ask the user to clarify which role.

### Phase 4 - Match Scoring & Chance Assessment

Score the resume against the job posting using weighted categories:

| Category | Weight | What to Compare |
|---|---|---|
| Technical Skills | 30% | Required/preferred tech vs resume skills and experience |
| Experience Level | 20% | Years and seniority match |
| Domain/Industry | 15% | Industry experience alignment |
| Education & Certs | 10% | Degree level, relevant certifications |
| Soft Skills & ATS Keywords | 15% | Keyword overlap, leadership signals |
| Location/Work Model | 10% | Location compatibility |

**Display a formatted scorecard:**

```
============================================
  RESUME MATCH SCORECARD
============================================
  Technical Skills    [========--]  82%  (30%)
  Experience Level    [=======---]  70%  (20%)
  Domain/Industry     [==========-] 90%  (15%)
  Education & Certs   [==========] 100%  (10%)
  Soft Skills & ATS   [======----]  60%  (15%)
  Location/Work Model [==========] 100%  (10%)
--------------------------------------------
  OVERALL SCORE:  81% - Competitive
============================================
```

**Chance assessment tiers:**
- **Strong (85-100%):** Excellent fit, high callback probability
- **Competitive (70-84%):** Good fit, worth applying with tailored resume
- **Possible (55-69%):** Decent chance if gaps are addressed well
- **Stretch (40-54%):** Significant gaps, needs strong narrative
- **Misaligned (<40%):** Major mismatch, consider carefully before applying

### Phase 5 - Gap Analysis

Categorize each gap found between the resume and the job requirements:

**Critical Gaps** (required skills/experience that are missing):
- List each with explanation of why it matters

**Moderate Gaps** (preferred qualifications that are missing):
- List each with potential ways to address

**Minor Gaps** (nice-to-haves):
- List each briefly

**Strengths to Highlight** (where resume exceeds requirements or has differentiators):
- List each with recommendation for how to leverage it

### Phase 6 - 5 Targeted Questions

Based on the specific gaps found in Phase 5, generate exactly 5 questions to fill in missing information. Use AskUserQuestion to ask **all 5 questions in a single prompt**.

Each question should:
- Be specific to a gap or opportunity found in the analysis
- Explain briefly why the question is being asked
- Focus on one of these areas: quantifiable achievements, adjacent/transferable experience, recent learning or certifications, leadership scope and impact, reframable experience

**Format the questions as a numbered list in one AskUserQuestion call:**

```
Based on my analysis, I have 5 questions to help strengthen your resume for this role:

1. [Question about specific gap] - This matters because [reason].
2. [Question about specific gap] - This matters because [reason].
3. [Question about specific gap] - This matters because [reason].
4. [Question about specific gap] - This matters because [reason].
5. [Question about specific gap] - This matters because [reason].

Please answer all 5 (write "N/A" for any that don't apply):
```

**Wait for ALL answers before proceeding to Phase 7.**

### Phase 7 - Generate Updated Resume

#### Step 1: Plan Content Changes

Based on the analysis and user answers, plan specific changes:

- **Summary:** Rewrite to mirror the job posting language and highlight relevant experience
- **Skills:** Reorder to put matching skills first; add any new skills from user answers
- **Experience bullets:** Rewrite key bullets to incorporate job-specific keywords and metrics from user answers; de-emphasize irrelevant bullets
- **New content:** Add any new achievements or experience from user answers
- **Constraint:** Keep the resume to 1 page maximum

#### Step 2: Generate the JSON Updates File

Write a structured JSON file to `/tmp/resume_updates.json`:

```json
{
  "summary": "Updated professional summary text tailored to the role...",
  "skills": ["Skill 1", "Skill 2", "Skill 3"],
  "experience": [
    {
      "match_text": "existing bullet text to find",
      "new_text": "replacement bullet text with keywords"
    }
  ],
  "add_bullets": [
    {
      "section": "Company Name or section heading to add under",
      "text": "New bullet point text from user answers"
    }
  ]
}
```

#### Step 3: Run the Generate Script

```bash
python3 .claude/skills/resume-update/scripts/generate_resume.py \
  --updates /tmp/resume_updates.json \
  --company "{company_name}" \
  --position "{short_position_name}"
```

The script handles:
- Opening the base `.docx` and modifying in-place (preserving fonts, styles, spacing)
- Sanitizing the company name (remove special chars, spaces to underscores)
- Abbreviating the position name (Senior -> Sr, Engineer -> Eng, etc.), max 30 chars
- Creating the output directory `~/Documents/jobHunt/{Company_Name}/`
- Collision prevention: if file exists, appends `_2`, `_3`, etc.
- Saving to `~/Documents/jobHunt/{Company_Name}/Hung_Muhamath_{Short_Position}.docx`

#### Step 4: Pandoc Fallback

If python-docx is unavailable, fall back to pandoc:
1. Write the resume content as markdown to a temp file
2. Convert using: `pandoc resume.md -o output.docx --reference-doc=~/Documents/Resume/Hung_Muhamath_Resume_2026.docx`
3. Save to the same output path

#### Step 5: Summary

Display:
- List of all changes made (summary rewritten, N bullets updated, N bullets added, skills reordered)
- Output file path
- Estimated new match score after changes
- Any remaining gaps that couldn't be addressed

## Error Handling

| Scenario | Action |
|---|---|
| WebFetch fails | Ask user to paste job posting text |
| Resume file not found | List files in `~/Documents/Resume/` and ask user |
| python-docx install fails | Try pandoc fallback |
| Both python-docx and pandoc fail | Output as markdown with manual conversion instructions |
| Ambiguous posting (multiple roles) | Ask user to clarify which role |
| JSON write fails | Print error and attempt inline generation |
