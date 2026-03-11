---
name: company-investigator
description: Researches companies from job posting URLs and generates comprehensive investigation reports. Use when the user provides a job posting URL, asks to research a company, investigate an employer, analyze a job opportunity, or wants a company deep dive before applying.
allowed-tools: [WebFetch, WebSearch, Write, Read, Grep, Glob, Bash]
---

# Company Investigator

Researches companies from job posting URLs and generates a comprehensive investigation report tailored for SWE job seekers, focusing on Engineering Culture, Growth & Funding, and Compensation & Career.

## Quick Start

The user provides a job posting URL. The skill does the rest:

1. Fetches the job posting
2. Identifies the company
3. Researches across multiple dimensions
4. Generates a markdown report
5. Saves to `~/documents/{company_name}/report.md`

## Workflow

### Step 1: Fetch Job Posting

Use WebFetch to retrieve the job posting page. Extract:

- **Company name** (from page content or URL pattern)
- **Role title** (e.g., "Senior Software Engineer")
- **Tech stack** (languages, frameworks, tools mentioned)
- **Requirements** (years of experience, skills, education)
- **Team/product area** (what they're building)
- **Location & remote policy**
- **Any salary/compensation info listed**

If WebFetch returns a 403/404, fall back to WebSearch with the URL to find cached or indexed versions of the posting.

### Step 2: Identify & Sanitize Company Name

Extract the company name from the job posting content or URL pattern (see Job Board URL Patterns below).

Sanitize for folder naming:
- Lowercase
- Replace spaces with hyphens
- Remove special characters
- Examples: "GameChanger" -> `gamechanger`, "Two Sigma" -> `two-sigma`, "Block, Inc." -> `block`

### Step 3: Research

Run WebSearch queries across these dimensions. Aim for 2-3 queries per section. Read the top results using WebFetch when needed to get detailed information.

**Company Overview:**
- `"{company}" crunchbase`
- `"{company}" what they do founded headquarters`

**Growth & Funding:**
- `"{company}" funding round investors valuation`
- `"{company}" revenue growth series`

**Engineering Culture:**
- `"{company}" engineering blog tech stack`
- `"{company}" github open source`
- `"{company}" AI machine learning engineering`

**Compensation & Career:**
- `"{company}" software engineer salary levels.fyi`
- `"{company}" glassdoor reviews engineer`

**Red Flags & Green Flags:**
- `"{company}" layoffs controversy`
- `"{company}" glassdoor work life balance reviews`
- `"{company}" best places to work awards`

### Step 4: Generate Report

Read the [TEMPLATE.md](TEMPLATE.md) and fill in every section with researched data. Guidelines:

- Use concrete numbers when available (funding amounts, headcount, salary ranges)
- Cite sources inline where possible
- Mark uncertain or unverified information with "[unverified]"
- If a section has no data, write "No public data found" rather than leaving it blank
- The TL;DR should be honest and opinionated - give a clear recommendation
- The Verdict should be one of: **Strong Match**, **Good Match**, **Proceed with Caution**, or **Pass**

### Step 5: Save Report

```bash
mkdir -p ~/documents/{sanitized_company_name}/
```

Then use Write to save the completed report to `~/documents/{sanitized_company_name}/report.md`.

Print the file path to the user when done.

## Job Board URL Patterns

Extract company name from common job board URLs:

| Platform | URL Pattern | Company Location |
|----------|-------------|------------------|
| Ashby | `jobs.ashbyhq.com/{company}/...` | Path segment after domain |
| Greenhouse | `boards.greenhouse.io/{company}/...` | Path segment after domain |
| Lever | `jobs.lever.co/{company}/...` | Path segment after domain |
| LinkedIn | URL contains company name in job description | Extract from page content |
| Workday | `{company}.wd5.myworkdayjobs.com/...` | Subdomain |
| careers page | `careers.{company}.com/...` | Subdomain parent |
| Generic | Any other URL | Extract from page content |

Always verify the extracted company name against the actual page content.

## Research Query Guide

Adapt queries based on what you learn. If initial searches reveal the company is a startup vs. public company, adjust:

**For startups:**
- Focus on funding stage, runway, investor quality
- Check if founders have previous exits
- Look for recent product launches or pivots

**For public companies:**
- Focus on stock performance, revenue growth, market position
- Check recent earnings and analyst sentiment
- Look for division-specific engineering culture info

**For stealth/early-stage companies:**
- Note limited public information in the report
- Focus on founder backgrounds and investor quality
- Check AngelList, Y Combinator, or other accelerator listings

## Edge Cases

**403/404 on job posting:**
Fall back to `WebSearch "{full_url}"` to find cached versions. Also try searching for the role title + company name.

**Stealth companies:**
If the company has very little public information, note this prominently in the TL;DR and focus the report on what IS available (founders, investors, job posting details).

**Missing salary data:**
Note that salary data was not found publicly. Suggest the user check levels.fyi, Glassdoor, Blind, or ask during the interview process.

**Company name ambiguity:**
If the company name is generic (e.g., "Block", "Signal"), add context to search queries like the industry or product to disambiguate.

## Usage Examples

### Example 1: Ashby Job Posting

```
User: https://jobs.ashbyhq.com/gamechanger/fa9afba4-2eba-46cb-80dc-353b8de05a28

I'll:
1. Fetch the Ashby posting
2. Extract "GameChanger" from URL + page content
3. Research GameChanger across all dimensions
4. Generate report from template
5. Save to ~/documents/gamechanger/report.md
```

### Example 2: Company Name Only

```
User: Research Stripe for me, I'm considering applying

I'll:
1. Skip job posting fetch (none provided)
2. Use "Stripe" as the company name
3. Research across all dimensions
4. Generate report from template
5. Save to ~/documents/stripe/report.md
```

### Example 3: LinkedIn Job Posting

```
User: Can you investigate this company? https://www.linkedin.com/jobs/view/123456

I'll:
1. Fetch the LinkedIn posting (may need WebSearch fallback)
2. Extract company name from page content
3. Research across all dimensions
4. Generate report from template
5. Save to ~/documents/{company}/report.md
```
