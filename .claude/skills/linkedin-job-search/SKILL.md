---
name: linkedin-job-search
description: |
  Searches LinkedIn and other job boards for jobs matching the user's requirements and generates a curated shortlist report. Use when the user asks to search for jobs, find open positions, look for roles, hunt for jobs, says "search LinkedIn for jobs", "find me jobs", "job search", "what jobs are available", "look for positions", or wants to find jobs matching specific criteria like role, location, company size, or tech stack.
allowed-tools: [WebSearch, WebFetch, Read, Write, Bash, Glob]
---

# LinkedIn Job Search

Searches LinkedIn and job boards for positions matching the user's requirements. Produces a curated shortlist of matching jobs with fit scores, saved as a markdown report.

## Quick Start

The user describes what they're looking for. The skill does the rest:

1. Reads the user's resume for context
2. Gathers search criteria (role, location, tech stack, preferences)
3. Searches LinkedIn and other job boards
4. Scores and ranks results against the user's profile
5. Generates a shortlist report
6. Saves to `~/documents/job-search/search-{date}.md`

## Workflow

### Step 1: Read User Profile

Read the base resume to understand the user's background:

```
~/Documents/Resume/Hung_Muhamath_Resume_2026.docx
```

Extract:
- Current/most recent title and seniority level
- Technical skills and languages
- Years of experience
- Industries worked in
- Education and certifications

If the resume file is not found, use Glob to search `~/Documents/Resume/` and ask the user which file to use. If no resume exists, ask the user to describe their background briefly.

### Step 2: Gather Search Criteria

The user may provide criteria upfront, or you may need to ask. Determine:

| Criterion | Example | Default |
|-----------|---------|---------|
| Role/Title | "Senior Software Engineer" | Infer from resume |
| Location | "Remote", "NYC", "Bay Area" | Ask user |
| Work Model | Remote / Hybrid / Onsite / Any | Any |
| Industry | Fintech, Healthcare, SaaS | Any |
| Company Stage | Startup, Mid-size, Enterprise | Any |
| Tech Stack | Python, TypeScript, React | Infer from resume |
| Seniority | Junior, Mid, Senior, Staff, Principal | Infer from resume |
| Salary Range | "$150k-$200k" | Don't filter |
| Exclusions | Companies/industries to skip | None |

If the user gives a simple request like "find me backend jobs in NYC", fill in gaps from the resume and proceed without asking unnecessary questions. Only ask if critical info is missing (at minimum: role and location preference).

### Step 3: Search for Jobs

Run multiple targeted WebSearch queries to find matching positions. Construct queries using this pattern:

**Primary searches (always run):**
```
site:linkedin.com/jobs "{role_title}" "{location}" {work_model}
```
```
site:linkedin.com/jobs "{role_title}" {key_technology_1} {key_technology_2}
```

**Supplementary searches (run 2-3 of these based on criteria):**
```
site:lever.co OR site:greenhouse.io OR site:ashbyhq.com "{role_title}" "{location}"
```
```
site:wellfound.com "{role_title}" {industry} {location}
```
```
"{role_title}" "{location}" hiring {current_year}
```
```
"{role_title}" remote {key_technology} hiring 2026
```

**Niche searches (based on user preferences):**
```
site:ycombinator.com/jobs "{role_title}" {technology}
```
```
site:jobs.lever.co "{role_title}" {location}
```
```
site:boards.greenhouse.io "{role_title}"
```

**Tips:**
- Run at least 4-6 different search queries to get broad coverage
- Use the user's specific tech stack keywords for more relevant results
- Include the current year in some queries to prioritize recent postings
- Vary the query structure to catch different listing formats

### Step 4: Fetch & Extract Job Details

For each promising result from search:

1. Use WebFetch to load the job posting page
2. Extract:
   - **Company name**
   - **Job title** (exact as listed)
   - **Location & work model** (remote/hybrid/onsite)
   - **Tech stack** (languages, frameworks, tools)
   - **Key requirements** (years of experience, must-haves)
   - **Salary/compensation** (if listed)
   - **Company size/stage** (if available)
   - **Application URL** (direct link to apply)
   - **Date posted** (if available)

3. If WebFetch fails on a URL (403, login wall), skip that listing and note it as "could not fetch details"

**Target: Collect 10-20 raw listings** before filtering.

### Step 5: Score & Rank

Score each job against the user's profile using these weighted criteria:

| Category | Weight | What to Compare |
|----------|--------|-----------------|
| Tech Stack Match | 30% | Required tech vs user's skills |
| Seniority Match | 20% | Level alignment with experience |
| Location/Work Model | 15% | Matches stated preference |
| Industry/Domain | 10% | Relevant domain experience |
| Company Stage | 10% | Matches stated preference |
| Compensation | 15% | Within stated range (if known) |

**Scoring:**
- **90-100%: Excellent Match** - Strong alignment across all criteria
- **75-89%: Good Match** - Solid fit with minor gaps
- **60-74%: Decent Match** - Worth considering, some gaps
- **Below 60%:** Exclude from shortlist

### Step 6: Generate Shortlist Report

Read the [TEMPLATE.md](TEMPLATE.md) and fill it in with:

- Top 10 results ranked by fit score
- Each listing with company, role, match score, key details, and apply link
- Summary statistics (total found, average match score, top companies)
- Quick-apply recommendations (top 3 strongest matches)

### Step 7: Save Report

```bash
mkdir -p ~/documents/job-search/
```

Save the completed report to `~/documents/job-search/search-{YYYY-MM-DD}.md` using the Write tool.

Print the file path and a summary of top 3 results to the user.

## Integration with Other Skills

After generating the shortlist, suggest next steps:

- **resume-update**: "Want me to tailor your resume for any of these roles?"
- **company-investigator**: "Want me to deep-dive into any of these companies?"

If the user says yes, reference the job posting URL from the shortlist when invoking those skills.

## Search Strategy Tips

### Maximize Coverage
- LinkedIn is the primary source but not the only one
- Many companies post on Lever, Greenhouse, Ashby, Workday
- YC's Work at a Startup and Wellfound are good for startup roles
- Run diverse queries to catch listings indexed differently

### Handle LinkedIn Limitations
- LinkedIn job pages behind login walls may not be fetchable via WebFetch
- When this happens, extract what you can from the search snippet (title, company, location)
- Use WebSearch to find the same posting on the company's careers page or another job board
- Note partial listings as "limited details - LinkedIn login required"

### Date Freshness
- Prioritize results that appear to be recently posted
- Include current year in search queries
- Note estimated posting date when available
- Flag listings that may be stale (no date, old language)

## Edge Cases

**User gives very broad criteria:**
Ask one clarifying question to narrow down (e.g., "Any preference on location or remote work?"). Don't over-ask -- start searching and refine from results.

**Very few results found:**
- Broaden search terms (drop one technology requirement)
- Try alternative job titles (e.g., "Backend Engineer" vs "Software Engineer - Backend")
- Search without site restrictions
- Report what was found and suggest broadening criteria

**Too many results:**
- Apply stricter scoring thresholds
- Focus on the top 10 most relevant
- Note that more exist and offer to search with tighter criteria

**User provides a specific company list:**
Search for openings at those specific companies instead of broad search.

**Salary not listed:**
Note "Not listed" in the report. Don't guess or estimate.

## Usage Examples

### Example 1: Specific Search

```
User: Find me senior backend engineer jobs in NYC, preferably at startups using Python or Go

I'll:
1. Read resume for full context
2. Search LinkedIn + startup boards for "Senior Backend Engineer" + NYC + Python/Go
3. Fetch and score 10-20 results
4. Generate ranked shortlist
5. Save to ~/documents/job-search/search-2026-03-11.md
```

### Example 2: Broad Search

```
User: Search for jobs that match my profile

I'll:
1. Read resume to determine role, skills, seniority
2. Ask about location/remote preference (only critical missing info)
3. Run searches based on inferred criteria
4. Score and rank results
5. Generate shortlist with recommendations
```

### Example 3: Targeted Company Search

```
User: Find open engineering positions at Stripe, Datadog, and Cloudflare

I'll:
1. Read resume for context
2. Search each company specifically for matching roles
3. Fetch job details from careers pages
4. Score against user's profile
5. Generate company-focused shortlist
```
