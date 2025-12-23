from agentic.orchestrator import AgentOrchestrator


if __name__ == "__main__":
    # -----------------------------
    # Input context (mock or real)
    # -----------------------------
    input_context = {
        "repo": {
            "github_url": "https://github.com/karpathy/micrograd"
        },
        "ppt": {
            "path": "sample_pitch.pptx"
        },
        "form": {
            "team_size": 3,
            "roles": ["backend", "ml", "frontend"]
        }
    }

    # -----------------------------
    # Manual judge inputs
    # -----------------------------
    human_inputs = {
        "UIUXAgent": "B",
        "InnovationAgent": "A"
    }

    # -----------------------------
    # Run JudgeX
    # -----------------------------
    orchestrator = AgentOrchestrator(persona="balanced")
    result = orchestrator.run(
        input_context=input_context,
        human_inputs=human_inputs
    )

    print("\n=== FINAL JUDGEMENT ===")
    print(result)
