#!/usr/bin/env python3
"""
Generate unified treaty markdown document from modules.
Formats content as treaty text (not code modules) with proper historical law references.
Creates numbered citation system and bibliography.
"""

import os
import re
from pathlib import Path
from collections import defaultdict

BASE = Path("/Users/36n9/CascadeProjects/ascw_diplomatic/UNIFIED_TREATY")
MODULES_DIR = BASE / "modules"
OUTPUT_DIR = BASE / "treaty_output"
OUTPUT_FILE = OUTPUT_DIR / "CURZIAN_SOVEREIGN_TREATY.md"

os.makedirs(OUTPUT_DIR, exist_ok=True)

# Global citation tracking
citations = {}
citation_counter = 1

def clean_module_content(content):
    """Clean module content to remove code references and repetitive citations while preserving treaty text."""
    global citation_counter, citations
    
    lines = content.split('\n')
    cleaned_lines = []
    
    # Track if we're in YAML frontmatter (only at beginning of file)
    in_yaml_frontmatter = False
    yaml_frontmatter_count = 0
    
    # Whitelist of allowed field prefixes that should be preserved
    allowed_prefixes = [
        'Citation:', 'Supremacy Root:', 'Historical Context:', 'Reference:', 
        'Verification:', 'Full Citation:', 'Translation:', 'Alternative Translation:',
    ]
    
    # Remove entire sections that are repetitive
    in_removal_section = False
    removal_sections = []
    
    # Extract citation information
    citation_info = None
    historical_law = None
    
    for line in lines:
        # Remove YAML frontmatter (between --- markers at start of file)
        if line.strip() == '---':
            yaml_frontmatter_count += 1
            if yaml_frontmatter_count == 1:  # First --- starts frontmatter
                continue
            elif yaml_frontmatter_count == 2:  # Second --- ends frontmatter
                continue
        if yaml_frontmatter_count == 1:  # Skip lines within frontmatter
            continue
        
        # Remove END OF MODULE markers
        if 'END OF MODULE' in line:
            continue
        
        # Skip citation extraction - don't add numbered references
        if line.strip().startswith('**Citation:'):
            continue
        
        # Extract historical law text
        if 'Historical Law Source:' in line or 'Historical Context:' in line:
            historical_law = line.strip()
        
        # Check if we're entering a removal section (case-insensitive)
        # Only match if this is a section header (starts with ##) and exact match
        if line.strip().startswith('##'):
            line_lower = line.strip().lower()
            # Check if this line exactly matches a removal section header
            for section in removal_sections:
                if section.lower() in line_lower:
                    in_removal_section = True
                    continue
        
        # Check if we're exiting a removal section (at a new section)
        if in_removal_section and line.strip().startswith('##'):
            in_removal_section = False
            # Don't add the section header if it's a removal section
            if any(section.lower() in line.lower() for section in removal_sections):
                continue
            # Otherwise, add the new section header
            cleaned_lines.append(line)
            continue
        
        # Skip if we're in a removal section
        if in_removal_section:
            continue
        
        # Remove HTML comments
        if line.strip().startswith('<!--'):
            continue
        if line.strip().startswith('-->'):
            continue
        
        # Skip YAML frontmatter detection - horizontal rules are used as section separators
        
        # Remove compiler validation sections
        if 'COMPILER VALIDATION' in line or 'CITATION CHECK' in line or 'KERNEL PRESERVATION' in line:
            continue
        
        # Remove checkbox items
        if re.match(r'^\s*-\s*\[x\]', line.strip()):
            continue
        if re.match(r'^\s*-\s*\[\s*\]', line.strip()):
            continue
        
        # Remove lines that look like code references (e.g., "LANGUAGE:", "UCI:", etc.)
        # But preserve allowed prefixes
        # Only match if line starts with uppercase letters followed by colon (not quoted text)
        if re.match(r'^\s*[A-Z_]+:', line.strip()) and not line.strip().startswith('"'):
            line_stripped = line.strip()
            is_allowed = any(line_stripped.startswith(prefix) for prefix in allowed_prefixes)
            if not is_allowed:
                continue
        
        # Keep all other content including native languages
        cleaned_lines.append(line)
    
    # Don't add citation references
    return '\n'.join(cleaned_lines), citation_info, historical_law

def format_as_treaty_text(content):
    """Format module content as treaty text rather than code module."""
    # Fix section headers - restore proper formatting
    content = re.sub(r'\*\*SECTION \d+:\s*\*\*', '**', content)
    content = re.sub(r'\*\*([A-Z_]+):\*\*', r'**\1:**', content)
    
    # Remove document name references (like "## 000 Acoto Alliance.Md")
    content = re.sub(r'^## \d+ .+\.Md\s*$', '', content, flags=re.MULTILINE)
    
    return content

def generate_bibliography():
    """Generate bibliography section from collected citations."""
    bib_lines = []
    bib_lines.append("---")
    bib_lines.append("")
    bib_lines.append("# Bibliography and Legal Citations")
    bib_lines.append("")
    bib_lines.append("This section catalogs all historical legal sources referenced throughout this treaty.")
    bib_lines.append("")
    
    # Sort citations by number
    sorted_citations = sorted(citations.items(), key=lambda x: x[1])
    
    for citation, num in sorted_citations:
        bib_lines.append(f"[{num}] {citation}")
        bib_lines.append("")
    
    return '\n'.join(bib_lines)

def extract_uci_from_filename(filename):
    """Extract UCI from module filename."""
    # Format: ASCW-001-HUMANITY-UNITY_LANGUAGE.md
    parts = filename.replace('.md', '').split('_')
    if len(parts) >= 2:
        return '_'.join(parts[:-1])  # Everything except the language part
    return filename

def generate_unified_treaty():
    """Generate unified treaty markdown from all modules."""
    global citation_counter, citations
    
    print("=" * 70)
    print("  GENERATING UNIFIED TREATY MARKDOWN")
    print("=" * 70)
    
    # Reset citation counter
    citation_counter = 1
    citations = {}
    
    # Get all module files
    module_files = sorted(MODULES_DIR.glob("*.md"))
    print(f"  Found {len(module_files)} module files")
    
    # Group modules by UCI
    uci_groups = {}
    for module_file in module_files:
        uci = extract_uci_from_filename(module_file.name)
        if uci not in uci_groups:
            uci_groups[uci] = []
        uci_groups[uci].append(module_file)
    
    print(f"  Found {len(uci_groups)} UCI groups")
    
    # Build unified document
    unified_content = []
    
    # Title page
    unified_content.append("# The Third Covenant of Nations")
    unified_content.append("")
    unified_content.append("## A Unified Treaty of Human Rights and Governance")
    unified_content.append("")
    unified_content.append("**Author:** H.M. Michael-Laurence: Curzi©")
    unified_content.append("**ISBN:** 979-8-90390-888-2")
    unified_content.append("")
    unified_content.append("---")
    unified_content.append("")
    
    # ASCW Framework Introduction
    unified_content.append("## ASCW Framework Overview")
    unified_content.append("")
    unified_content.append("This treaty is compiled using the ASCW (Advanced Sovereign Civilization Wisdom) Legal Framework, established in 2026 to create a comprehensive system for governance, mediation, and cultural preservation. The ASCW framework provides the foundational structure for all treaty operations and is applied consistently throughout this document.")
    unified_content.append("")
    unified_content.append("### Historical Legal Foundation")
    unified_content.append("")
    unified_content.append("**Supremacy Root:** ASCW Legal Tradition (Space Between Spaces Civilization)")
    unified_content.append("")
    unified_content.append("**Historical Context:** The ASCW Mediation Charter was established in 2026 to create a comprehensive framework for mediation as the primary conflict resolution method under the ASCW treaty. This framework builds upon ancient wisdom traditions while providing modern operational structures for international cooperation.")
    unified_content.append("")
    unified_content.append("### Core Principles")
    unified_content.append("")
    unified_content.append("- **Natural Law Foundation:** All treaty provisions are grounded in universal natural law principles")
    unified_content.append("- **Tri-Pillar Structure:** Governance is organized through Crown, Ministry, and Individual pillars")
    unified_content.append("- **Cultural Sovereignty:** Each culture maintains authority over its own legal traditions")
    unified_content.append("- **Consensus Decision-Making:** All amendments require unanimous agreement")
    unified_content.append("- **Mediation as Primary Resolution:** Conflict resolution prioritizes mediation over adversarial processes")
    unified_content.append("")
    unified_content.append("### Legal Authority")
    unified_content.append("")
    unified_content.append("The ASCW framework derives its authority from the Space Between Spaces Civilization and operates through the ACOTO (ASCW Cooperation Treaty Organization) Alliance Charter. All historical laws referenced in this document are adapted to align with these foundational principles while preserving their original cultural and legal integrity.")
    unified_content.append("")
    unified_content.append("### Application to Treaty Structure")
    unified_content.append("")
    unified_content.append("Each historical law module in this treaty is structured to demonstrate its alignment with the ASCW framework. The Tri-Pillar alignment (Crown, Ministry, Individual) provides the operational structure, while the Fourth-Dimensional Metadata ensures temporal continuity and causal integrity across all treaty provisions.")
    unified_content.append("")
    unified_content.append("---")
    unified_content.append("")
    
    # Process each UCI group as a chapter
    for uci in sorted(uci_groups.keys()):
        modules = uci_groups[uci]
        
        # Process each module in this UCI group first to check for content
        group_content = []
        for module_file in modules:
            try:
                with open(module_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Clean and format
                cleaned, citation_info, historical_law = clean_module_content(content)
                formatted = format_as_treaty_text(cleaned)
                
                # Only add if there's actual content
                if formatted and formatted.strip():
                    group_content.append(formatted)
                    group_content.append("---")
                else:
                    print(f"  Skipped empty module: {module_file.name}")
                
                print(f"  Processed {module_file.name}")
            except Exception as e:
                print(f"  Warning: Could not process {module_file}: {e}")
        
        # Only add content if there's content in this group (no chapter headers)
        if group_content:
            unified_content.extend(group_content)
    
    # Don't add bibliography - citations disabled
    
    # Write unified document
    unified_text = '\n'.join(unified_content)
    
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        f.write(unified_text)
    
    print(f"\n  Unified treaty written: {OUTPUT_FILE}")
    print(f"  Size: {len(unified_text):,} characters")
    print(f"  Citations cataloged: {len(citations)}")
    print()
    print("  Next step: Run build_treaty_pdf.py to render to PDF")
    print()

if __name__ == "__main__":
    generate_unified_treaty()
