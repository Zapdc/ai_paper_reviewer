import re
from typing import Dict, List

# Regex patterns for APA, MLA, and DOIs
APA_IN_TEXT = re.compile(r"\([A-Z][A-Za-z\-]+,\s*\d{4}[a-z]?\)")
MLA_IN_TEXT = re.compile(r"\([A-Z][A-Za-z\-]+\s*(?:\d+)?\)")  # very rough heuristic
DOI_PATTERN = re.compile(r"10\.\d{4,9}/[-._;()/:A-Z0-9]+", re.I)


def _extract_references_block(text: str) -> str:
    """Extract the References section (supports References, Reference, REFRENCE, ❖ REFRENCE:, etc.)."""
    patterns = [
        r"(?:^|\n)\s*references?\s*:?\s*(?:\n|$)",     # References or Reference
        r"(?:^|\n)\s*refre?nce\s*:?\s*(?:\n|$)",       # Misspelling "REFRENCE"
        r"(?:^|\n)\s*❖\s*refre?nce\s*:?\s*(?:\n|$)",   # "❖ REFRENCE:"
    ]
    for pattern in patterns:
        m = re.search(pattern, text, flags=re.I)
        if m:
            return text[m.end():]
    return ""


def _parse_reference_titles(ref_block: str) -> List[str]:
    """Try to capture reference titles from the reference block."""
    lines = [l.strip() for l in ref_block.splitlines() if l.strip()]
    titles = []

    for ln in lines:
        patterns = [
            r"\)\.?\s+(.*?)(?:\.\s+[A-Z]|\.?$)",  # Author (Year). Title. Journal
            r"\.\s+(.*?)(?:\.\s+[A-Z]|\.?$)",     # Author. Title. Journal
            r"\"(.*?)\"",                         # "Title in quotes"
            r"([A-Z][^.]{10,200})",               # Capitalized title-like text
        ]
        for pattern in patterns:
            m = re.search(pattern, ln)
            if m:
                title = m.group(1).strip()
                if 10 <= len(title) <= 200 and not title.isupper():
                    titles.append(title)
                    break

    # Deduplicate while preserving order
    seen, out = set(), []
    for t in titles:
        if t not in seen:
            seen.add(t)
            out.append(t)
    return out


def check_style(text: str) -> Dict[str, List[str]]:
    """Run heuristic checks for in-text citations and references."""
    report = {
        "in_text_citations": [],
        "reference_issues": [],
        "general_format": [],
        "parsed_reference_titles": []
    }

    # In-text citations
    apa_hits = APA_IN_TEXT.findall(text)
    mla_hits = MLA_IN_TEXT.findall(text)
    if not apa_hits and not mla_hits:
        report["in_text_citations"].append(
            "No obvious APA (Author, Year) or MLA (Author page) style citations detected in body text."
        )

    # References section
    ref_block = _extract_references_block(text)
    if not ref_block:
        report["reference_issues"].append("Could not find a References section heading.")
    else:
        dois = DOI_PATTERN.findall(ref_block)
        if len(dois) == 0:
            report["reference_issues"].append(
                "No DOIs detected; consider adding DOIs where available (APA recommends them)."
            )
        if re.search(r"\bet al\b(?!\.)", ref_block):
            report["reference_issues"].append("'et al' should be followed by a period: 'et al.' (APA).")

        report["parsed_reference_titles"] = _parse_reference_titles(ref_block)

    # General formatting checks
    if not re.search(r"\babstract\b", text, re.I):
        report["general_format"].append("No Abstract section found.")
    if len(text.split()) < 1200:
        report["general_format"].append("Manuscript seems short (< ~1200 words).")

    return report


# Example usage:
if __name__ == "__main__":
    with open("louisiana_tax.txt", "r", encoding="utf-8") as f:
        text = f.read()

    result = check_style(text)
    print(result)
