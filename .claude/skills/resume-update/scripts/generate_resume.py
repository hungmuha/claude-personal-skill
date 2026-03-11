#!/usr/bin/env python3
"""
Generate a tailored resume .docx by applying structured updates to a base resume.

Supports both standard paragraph-based and text-box-based document layouts.

Usage:
    python3 generate_resume.py --updates /tmp/resume_updates.json --company "Acme Corp" --position "Senior Software Engineer"
"""

import argparse
import json
import os
import re
import sys
from pathlib import Path


# Position abbreviations for filename
ABBREVIATIONS = {
    "Senior": "Sr",
    "Junior": "Jr",
    "Engineer": "Eng",
    "Engineering": "Eng",
    "Developer": "Dev",
    "Development": "Dev",
    "Manager": "Mgr",
    "Management": "Mgmt",
    "Director": "Dir",
    "Associate": "Assoc",
    "Assistant": "Asst",
    "Administrator": "Admin",
    "Principal": "Princ",
    "Specialist": "Spec",
    "Architect": "Arch",
    "Consultant": "Consult",
    "Coordinator": "Coord",
    "Representative": "Rep",
    "Analyst": "Anlst",
    "Technical": "Tech",
    "Technology": "Tech",
    "Software": "SW",
    "Hardware": "HW",
    "Infrastructure": "Infra",
    "Operations": "Ops",
    "Information": "Info",
    "Application": "App",
    "Applications": "Apps",
    "Platform": "Plat",
    "Lead": "Lead",
    "Staff": "Staff",
}

MAX_POSITION_LENGTH = 30


def sanitize_company_name(name: str) -> str:
    """Remove special characters and replace spaces with underscores."""
    sanitized = re.sub(r"[^\w\s-]", "", name)
    sanitized = re.sub(r"[\s-]+", "_", sanitized.strip())
    return sanitized


def abbreviate_position(position: str) -> str:
    """Abbreviate position name and enforce max length."""
    words = position.split()
    abbreviated = []
    for word in words:
        abbreviated.append(ABBREVIATIONS.get(word, word))
    result = "_".join(abbreviated)
    if len(result) > MAX_POSITION_LENGTH:
        result = result[:MAX_POSITION_LENGTH].rstrip("_")
    return result


def get_output_path(output_dir: str, company: str, position: str) -> Path:
    """Build output path with collision prevention."""
    company_dir = Path(output_dir) / sanitize_company_name(company)
    company_dir.mkdir(parents=True, exist_ok=True)

    short_pos = abbreviate_position(position)
    base_name = f"Hung_Muhamath_{short_pos}"
    candidate = company_dir / f"{base_name}.docx"

    if not candidate.exists():
        return candidate

    counter = 2
    while True:
        candidate = company_dir / f"{base_name}_{counter}.docx"
        if not candidate.exists():
            return candidate
        counter += 1


def replace_paragraph_text_preserve_format(paragraph, new_text: str):
    """Replace paragraph text while preserving the formatting of the first run."""
    from docx.oxml.ns import qn

    runs = paragraph.findall(qn("w:r"))
    if not runs:
        # Create a run with the text
        from lxml import etree
        from docx.oxml import OxmlElement

        r_elem = OxmlElement("w:r")
        t_elem = etree.SubElement(r_elem, qn("w:t"))
        t_elem.text = new_text
        t_elem.set(qn("xml:space"), "preserve")
        paragraph.append(r_elem)
        return

    # Set first run's text to new_text, clear the rest
    first_run = runs[0]
    t_elements = first_run.findall(qn("w:t"))
    if t_elements:
        t_elements[0].text = new_text
        t_elements[0].set(qn("xml:space"), "preserve")
        # Remove extra t elements in first run
        for t in t_elements[1:]:
            first_run.remove(t)
    else:
        from lxml import etree

        t_elem = etree.SubElement(first_run, qn("w:t"))
        t_elem.text = new_text
        t_elem.set(qn("xml:space"), "preserve")

    # Clear remaining runs
    for run in runs[1:]:
        for t in run.findall(qn("w:t")):
            t.text = ""


def get_paragraph_text(para_element):
    """Extract text from a paragraph XML element."""
    from docx.oxml.ns import qn

    texts = para_element.findall(f".//{qn('w:t')}")
    return "".join(t.text for t in texts if t.text)


def get_all_textbox_paragraphs(doc):
    """Get all paragraphs from text boxes in the document, grouped by text box."""
    from docx.oxml.ns import qn

    ns_wps = "http://schemas.microsoft.com/office/word/2010/wordprocessingShape"
    body = doc.element.body
    txbx_elements = body.findall(f".//{{{ns_wps}}}txbx")

    textboxes = []
    for txbx in txbx_elements:
        paras = txbx.findall(f".//{qn('w:p')}")
        textboxes.append(paras)

    return textboxes


def find_paragraph_by_text(paragraphs, search_text, threshold=0.6, skip_indices=None):
    """Find a paragraph element that matches the search text."""
    search_lower = search_text.lower().strip()
    skip = skip_indices or set()
    for i, para in enumerate(paragraphs):
        if i in skip:
            continue
        para_text = get_paragraph_text(para).strip().lower()
        if not para_text:
            continue
        if search_lower in para_text or para_text in search_lower:
            return i
        search_words = set(search_lower.split())
        para_words = set(para_text.split())
        if not search_words:
            continue
        overlap = len(search_words & para_words) / len(search_words)
        if overlap >= threshold:
            return i
    return None


def apply_updates_textbox(doc, updates):
    """Apply updates to a text-box-based document."""
    textboxes = get_all_textbox_paragraphs(doc)

    if not textboxes:
        print("  No text boxes found, falling back to standard paragraphs")
        apply_updates_standard(doc, updates)
        return

    # Flatten all paragraphs from all text boxes for searching
    all_paras = []
    para_to_textbox = {}
    for tb_idx, tb_paras in enumerate(textboxes):
        for p_idx, para in enumerate(tb_paras):
            flat_idx = len(all_paras)
            all_paras.append(para)
            para_to_textbox[flat_idx] = (tb_idx, p_idx)

    # Update summary
    if "summary" in updates and updates["summary"]:
        summary_idx = find_paragraph_by_text(all_paras, "SUMMARY")
        if summary_idx is not None:
            # Find the next non-empty paragraph (the summary text)
            for i in range(summary_idx + 1, len(all_paras)):
                text = get_paragraph_text(all_paras[i]).strip()
                if text and len(text) > 50:
                    replace_paragraph_text_preserve_format(all_paras[i], updates["summary"])
                    print(f"  Updated summary section")
                    break

    # Update skills - handle multi-line skills sections
    if "skills" in updates and updates["skills"]:
        skills_idx = find_paragraph_by_text(all_paras, "SKILLS")
        if skills_idx is not None:
            # Skills are in subsequent paragraphs, each is a category line
            for skill_update in updates["skills"]:
                category = skill_update.get("category", "")
                new_text = skill_update.get("text", "")
                if not category or not new_text:
                    continue
                # Search for the category line after SKILLS heading
                for i in range(skills_idx + 1, min(skills_idx + 10, len(all_paras))):
                    para_text = get_paragraph_text(all_paras[i]).strip()
                    if para_text.lower().startswith(category.lower()):
                        replace_paragraph_text_preserve_format(all_paras[i], new_text)
                        print(f"  Updated skills: {category}")
                        break

    # Replace experience bullets
    if "experience" in updates:
        # Track which paragraphs have been modified to avoid double-matching
        modified_indices = set()
        # Track per-textbox modified indices
        tb_modified = {}

        for update in updates["experience"]:
            match_text = update.get("match_text", "")
            new_text = update.get("new_text", "")
            if not match_text or not new_text:
                continue

            # Handle multi-paragraph bullets (text split across 2 paragraphs)
            clear_next = update.get("clear_next", False)

            # Optionally restrict search to a specific textbox index
            tb_index = update.get("textbox", None)

            if tb_index is not None and tb_index < len(textboxes):
                # Search only within the specified textbox
                search_paras = textboxes[tb_index]
                if tb_index not in tb_modified:
                    tb_modified[tb_index] = set()
                local_idx = find_paragraph_by_text(search_paras, match_text, skip_indices=tb_modified[tb_index])
                if local_idx is not None:
                    replace_paragraph_text_preserve_format(search_paras[local_idx], new_text)
                    tb_modified[tb_index].add(local_idx)
                    print(f"  Replaced bullet (tb{tb_index}): '{match_text[:50]}...'")
                else:
                    print(f"  Warning: Could not find bullet in tb{tb_index}: '{match_text[:50]}...'")
            else:
                # Search all paragraphs, skipping already-modified ones
                idx = None
                search_lower = match_text.lower().strip()
                for i, para in enumerate(all_paras):
                    if i in modified_indices:
                        continue
                    para_text = get_paragraph_text(para).strip().lower()
                    if not para_text:
                        continue
                    if search_lower in para_text or para_text in search_lower:
                        idx = i
                        break
                    search_words = set(search_lower.split())
                    para_words = set(para_text.split())
                    if search_words and len(search_words & para_words) / len(search_words) >= 0.6:
                        idx = i
                        break

                if idx is not None:
                    replace_paragraph_text_preserve_format(all_paras[idx], new_text)
                    modified_indices.add(idx)
                    if clear_next and idx + 1 < len(all_paras):
                        replace_paragraph_text_preserve_format(all_paras[idx + 1], "")
                        modified_indices.add(idx + 1)
                    print(f"  Replaced bullet: '{match_text[:50]}...'")
                else:
                    print(f"  Warning: Could not find bullet: '{match_text[:50]}...'")

    # Add new bullets (clone a nearby bullet's formatting)
    if "add_bullets" in updates:
        from copy import deepcopy
        from docx.oxml.ns import qn

        for addition in updates["add_bullets"]:
            after_text = addition.get("after", "")
            text = addition.get("text", "")
            if not after_text or not text:
                continue

            idx = find_paragraph_by_text(all_paras, after_text)
            if idx is not None:
                ref_para = all_paras[idx]
                new_para = deepcopy(ref_para)
                # Clear all text in the clone
                for t in new_para.findall(f".//{qn('w:t')}"):
                    t.text = ""
                # Set first run's text
                runs = new_para.findall(qn("w:r"))
                if runs:
                    t_elems = runs[0].findall(qn("w:t"))
                    if t_elems:
                        t_elems[0].text = text
                        t_elems[0].set(qn("xml:space"), "preserve")
                ref_para.addnext(new_para)
                print(f"  Added bullet after '{after_text[:40]}...'")
            else:
                print(f"  Warning: Could not find location for new bullet: '{after_text[:40]}...'")


def apply_updates_standard(doc, updates):
    """Apply updates to a standard paragraph-based document (fallback)."""
    paragraphs = doc.paragraphs

    if "summary" in updates and updates["summary"]:
        for i, para in enumerate(paragraphs):
            text = para.text.strip().lower()
            if text in ("summary", "professional summary", "profile", "objective"):
                if i + 1 < len(paragraphs):
                    para_el = paragraphs[i + 1]._element
                    replace_paragraph_text_preserve_format(para_el, updates["summary"])
                    print(f"  Updated summary section")
                break

    if "experience" in updates:
        for update in updates["experience"]:
            match_text = update.get("match_text", "")
            new_text = update.get("new_text", "")
            if not match_text or not new_text:
                continue
            para_elements = [p._element for p in paragraphs]
            idx = find_paragraph_by_text(para_elements, match_text)
            if idx is not None:
                replace_paragraph_text_preserve_format(para_elements[idx], new_text)
                print(f"  Replaced bullet: '{match_text[:50]}...'")


def main():
    parser = argparse.ArgumentParser(
        description="Generate a tailored resume .docx from structured updates."
    )
    parser.add_argument(
        "--updates",
        required=True,
        help="Path to JSON file with resume updates",
    )
    parser.add_argument(
        "--company",
        required=True,
        help="Company name (will be sanitized for directory name)",
    )
    parser.add_argument(
        "--position",
        required=True,
        help="Position name (will be abbreviated for filename)",
    )
    parser.add_argument(
        "--base-resume",
        default=os.path.expanduser(
            "~/Documents/Resume/Hung_Muhamath_Resume_2026.docx"
        ),
        help="Path to base resume .docx (default: ~/Documents/Resume/Hung_Muhamath_Resume_2026.docx)",
    )
    parser.add_argument(
        "--output-dir",
        default=os.path.expanduser("~/Documents/jobHunt"),
        help="Base output directory (default: ~/Documents/jobHunt/)",
    )

    args = parser.parse_args()

    if not os.path.isfile(args.base_resume):
        print(f"Error: Base resume not found at '{args.base_resume}'", file=sys.stderr)
        sys.exit(1)

    try:
        with open(args.updates, "r") as f:
            updates = json.load(f)
    except FileNotFoundError:
        print(f"Error: Updates file not found at '{args.updates}'", file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON in updates file: {e}", file=sys.stderr)
        sys.exit(1)

    if not isinstance(updates, dict):
        print("Error: Updates JSON must be an object", file=sys.stderr)
        sys.exit(1)

    try:
        from docx import Document
    except ImportError:
        print(
            "Error: python-docx is not installed. Install with: pip3 install python-docx",
            file=sys.stderr,
        )
        sys.exit(1)

    print(f"Opening base resume: {args.base_resume}")
    doc = Document(args.base_resume)

    print("Applying updates...")
    apply_updates_textbox(doc, updates)

    output_path = get_output_path(args.output_dir, args.company, args.position)

    doc.save(str(output_path))
    print(f"\nResume saved to: {output_path}")


if __name__ == "__main__":
    main()
