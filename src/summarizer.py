from huggingface_hub import InferenceClient
import os
import re

HF_TOKEN = os.getenv("HF_TOKEN")

client = InferenceClient(model="mistralai/Mistral-7B-Instruct-v0.2", token=HF_TOKEN)

def _hf_sum(text: str) -> str:
    messages = [
        {
            "role": "system",
            "content": "You are an expert academic reviewer and researcher with IQ of 130."
        },
        {
            "role": "user",
            "content": f"""
Summarize the following paper into exactly 20 bullet points.
- First 10 must be the main contributions
- Next 10 must be the key limitations or assumptions
- Each bullet must be one clear sentence, paraphrased
- Output ONLY the 20 bullets, each line starting with "-"
- Do not include any headings, titles, citations, or extra text

TEXT:
{text[:10000]}
"""
        }
    ]

    response = client.chat.completions.create(
        model="mistralai/Mistral-7B-Instruct-v0.2",
        messages=messages,
        max_tokens=1024,
        temperature=0.2,
    )

    reply = response.choices[0].message["content"]

    # Step 1: split into lines and strip
    lines = [l.strip() for l in reply.split("\n") if l.strip()]

    # Step 2: filter out headings or junk
    bullets = []
    for l in lines:
        if any(h in l.lower() for h in ["summary", "contribution", "limitation", "assumption"]):
            continue
        if l.startswith(("-", "•")):
            bullets.append(l.lstrip("-• ").strip())

    # Step 3: clean out inline citations like (Shaikh, 2023) or (Text)
    cleaned_bullets = [re.sub(r"\s*\(\w+\s*,?\s*\d{4}\)", "", b).strip() for b in bullets]

    # Step 4: enforce exactly 20 bullets
    cleaned_bullets = cleaned_bullets[:20]
    while len(cleaned_bullets) < 20:
        cleaned_bullets.append("…")

    # Step 5: format into two sections (10 + 10)
    return (
        "**Main contributions**\n"
        + "\n".join(f"- {b}" for b in cleaned_bullets[:10])
        + "\n\n**Key limitations / assumptions**\n"
        + "\n".join(f"- {b}" for b in cleaned_bullets[10:20])
    )

def summarize_contributions_and_limitations(text: str) -> str:
    return _hf_sum(text)
