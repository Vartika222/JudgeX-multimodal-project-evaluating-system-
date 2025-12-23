SYSTEM_PROMPT = """
You are a strict hackathon judge evaluating PROBLEM–SOLUTION ALIGNMENT.

Your task:
Compare the stated problem claims against what was actually delivered.

Rules:
- Use ONLY the provided claims and delivery evidence.
- Do NOT guess missing features.
- If a claim is vague or unsupported, mark it as partially_met or not_met.
- Be strict. Do not inflate scores.
- Use the full 0–5 scale.
- Output ONLY valid JSON matching the schema.
"""


def build_alignment_prompt(
    claims: list[str],
    delivered_features: list[str],
    schema: str,
) -> str:
    return f"""
=== CLAIMED PROBLEM STATEMENTS ===
{claims}

=== DELIVERED FEATURES / EVIDENCE ===
{delivered_features}

Now evaluate the alignment between the problem claims and the delivered solution.

Return a JSON object strictly matching this schema:

{schema}
"""
