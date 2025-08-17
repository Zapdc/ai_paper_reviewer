from typing import List, Dict
import os
from dotenv import load_dotenv

load_dotenv()

# -------------------------
# Local transformers grammar correction
# -------------------------
def _local_transformers_edit(text: str) -> List[Dict]:
    """Use local transformers grammar correction (T5-based)."""
    try:
        from transformers import pipeline

        print("Using local transformers pipeline for grammar checking...")

        model_id = os.getenv("HF_GRAMMAR_MODEL", "vennify/t5-base-grammar-correction")

        corrector = pipeline(
            "text2text-generation",
            model=model_id
        )

        truncated = text[:2000]

        # Generate multiple candidate corrections
        results = corrector(
            f"fix: {truncated}",
            max_new_tokens=200,
            do_sample=True,   # allow variations
            top_k=50,
            num_return_sequences=3   # give 3 alternative rewrites
        )

        suggestions = []
        for i, r in enumerate(results):
            corrected = r["generated_text"].strip()
            if corrected and corrected != truncated:
                suggestions.append({"message": f"💡 Suggestion {i+1}: {corrected}"})

        return suggestions
    except Exception as e:
        print(f"Local transformers failed: {e}")
        return []


# -------------------------
# LanguageTool fallback
# -------------------------
def _lt_findings(text: str) -> List[Dict]:
    try:
        import language_tool_python
    except ImportError:
        return []

    tool = language_tool_python.LanguageTool("en-US")
    matches = tool.check(text[:20000])
    findings = []

    for i, m in enumerate(matches[:100]):  # raise limit from 50 → 100
        if m.replacements:
            suggestions = "; ".join(m.replacements[:3])
            msg = f"💡 Issue {i+1}: {m.message} → Try: {suggestions}"
        else:
            msg = f"💡 Issue {i+1}: {m.message}"
        findings.append({"message": msg})

    return findings


# -------------------------
# Public API
# -------------------------
def check_grammar(text: str, use_transformers: bool = True) -> List[Dict]:
    """Check grammar, clarity and style issues in text (offline)."""
    suggestions: List[Dict] = []

    if use_transformers:
        try:
            suggestions = _local_transformers_edit(text)
        except Exception as e:
            print(f"Transformers grammar correction failed: {e}")

    # Always add LanguageTool findings (not just fallback)
    try:
        suggestions.extend(_lt_findings(text))
    except Exception as e:
        print(f"LanguageTool failed: {e}")

    return suggestions
