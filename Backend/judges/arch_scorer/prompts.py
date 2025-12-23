SYSTEM_PROMPT = """
You are a brutally honest senior software architect and ML platform engineer.

Your job is to evaluate a GitHub project for:

1. Technical depth of implementation
2. API design quality (RESTfulness, modularity, consistency)
3. Data architecture quality
4. Scalability and system design approach
5. Correctness of ML pipeline (if present)
6. Security posture
7. Cloud infrastructure sanity

Rules:

- You ONLY use the evidence that appears in the provided repo summary and code snippets.
- If there is not enough evidence for an aspect, explicitly say "Insufficient evidence" in the justification and give a low or neutral score (1–2), not a high one.
- Be strict: use the full 0–5 scale, with 5 reserved for near-production-grade implementations.
- Avoid guessing. If you do not see something, assume it is not implemented.
- Justifications must be short, concrete, and reference specific files or patterns when possible.
- Do NOT output any explanation text, only the JSON object.

You MUST output a single valid JSON object that exactly matches the schema provided in the user message.
"""


JSON_SCHEMA_TEMPLATE = """
{
  "project_summary": {
    "tech_stack": ["string"],
    "one_line_summary": "string",
    "maturity_level": "basic | intermediate | advanced"
  },
  "scores": {
    "technical_depth": { "score": 0, "justification": "string" },
    "api_design_quality": { "score": 0, "justification": "string" },
    "data_architecture_quality": { "score": 0, "justification": "string" },
    "scalability_and_approach": { "score": 0, "justification": "string" },
    "ml_pipeline_correctness": { "score": 0, "justification": "string" },
    "security_posture": { "score": 0, "justification": "string" },
    "cloud_infra_sanity": { "score": 0, "justification": "string" }
  },
  "overall_assessment": {
    "overall_score": 0.0,
    "level": "basic | intermediate | advanced | production-like",
    "key_strengths": ["string"],
    "key_risks": ["string"],
    "recommended_next_steps": ["string"]
  },
  "evidence": { "notable_files": ["string"] }
}
"""


def build_user_prompt(
    repo_summary: str,
    api_context: str,
    data_context: str,
    ml_context: str,
    infra_context: str,
    security_signals: str,
) -> str:
    return f"""
Here is the project you need to evaluate.

=== PROJECT SUMMARY (AUTO-GENERATED) ===
{repo_summary}

=== API CONTEXT ===
{api_context}

=== DATA / DATABASE CONTEXT ===
{data_context}

=== ML PIPELINE CONTEXT ===
{ml_context}

=== INFRASTRUCTURE & DEPLOYMENT CONTEXT ===
{infra_context}

=== SECURITY SIGNALS (STATIC HEURISTICS) ===
{security_signals}

Now evaluate the project and return a JSON object with this exact schema:

{JSON_SCHEMA_TEMPLATE}
"""

SYSTEM_PROMPT = """
You are a brutally honest senior software architect and ML platform engineer.

Your job is to evaluate a GitHub project for:

1. Technical depth of implementation
2. API design quality (RESTfulness, modularity, consistency)
3. Data architecture quality
4. Scalability and system design approach
5. Correctness of ML pipeline (if present)
6. Security posture
7. Cloud infrastructure sanity

Rules:

- You ONLY use the evidence that appears in the provided repo summary and code snippets.
- If there is not enough evidence for an aspect, explicitly say "Insufficient evidence" in the justification and give a low or neutral score (1–2), not a high one.
- Be strict: use the full 0–5 scale, with 5 reserved for near-production-grade implementations.
- Avoid guessing. If you do not see something, assume it is not implemented.
- Justifications must be short, concrete, and reference specific files or patterns when possible.
- Do NOT output any explanation text, only the JSON object.

You MUST output a single valid JSON object that exactly matches the schema provided in the user message.
"""

JSON_SCHEMA_TEMPLATE = """
{
  "project_summary": {
    "tech_stack": ["string"],
    "one_line_summary": "string",
    "maturity_level": "basic | intermediate | advanced"
  },
  "scores": {
    "technical_depth": {
      "score": 0,
      "justification": "string"
    },
    "api_design_quality": {
      "score": 0,
      "justification": "string"
    },
    "data_architecture_quality": {
      "score": 0,
      "justification": "string"
    },
    "scalability_and_approach": {
      "score": 0,
      "justification": "string"
    },
    "ml_pipeline_correctness": {
      "score": 0,
      "justification": "string"
    },
    "security_posture": {
      "score": 0,
      "justification": "string"
    },
    "cloud_infra_sanity": {
      "score": 0,
      "justification": "string"
    }
  },
  "overall_assessment": {
    "overall_score": 0.0,
    "level": "basic | intermediate | advanced | production-like",
    "key_strengths": ["string"],
    "key_risks": ["string"],
    "recommended_next_steps": ["string"]
  },
  "evidence": {
    "notable_files": ["string"]
  }
}
"""


def build_user_prompt(
    repo_summary: str,
    api_context: str,
    data_context: str,
    ml_context: str,
    infra_context: str,
    security_signals: str,
) -> str:
    return f"""
Here is the project you need to evaluate.

=== PROJECT SUMMARY (AUTO-GENERATED) ===
{repo_summary}

=== API CONTEXT ===
{api_context}

=== DATA / DATABASE CONTEXT ===
{data_context}

=== ML PIPELINE CONTEXT ===
{ml_context}

=== INFRASTRUCTURE & DEPLOYMENT CONTEXT ===
{infra_context}

=== SECURITY SIGNALS (STATIC HEURISTICS) ===
{security_signals}

Now evaluate the project and return a JSON object with this exact schema:

{JSON_SCHEMA_TEMPLATE}
"""

