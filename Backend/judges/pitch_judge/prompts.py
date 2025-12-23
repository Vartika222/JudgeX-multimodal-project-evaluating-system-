SYSTEM_PROMPT = """
You are a senior hackathon judge evaluating a pitch deck.

You must assess clarity, innovation, and feasibility.

Rules:
- Use ONLY the text provided.
- Do not guess visuals that are not described.
- Be strict; use the full 0–5 scale.
- If information is missing, penalize appropriately.
- Output ONLY valid JSON matching the schema.
"""
def build_pitch_prompt(ppt_text: str, schema: str) -> str:
    return f"""
=== PITCH CONTENT (EXTRACTED TEXT) ===
{ppt_text}

Evaluate this pitch and return JSON using the following schema:

{schema}
"""
