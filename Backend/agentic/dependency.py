from typing import Dict
from .memory import JudgeMemory


class DependencyGate:
    """
    Decides whether an agent should run based on available context.
    """

    RULES = {
        "ArchitectureAgent": ["repo"],
        "AlignmentAgent": ["repo", "problem_statement"],
        "PPTAgent": ["ppt"],
        "TeamAgent": ["form"],
        "InnovationAgent": ["repo"],
        "UIUXAgent": ["ui_assets"],
    }

    @classmethod
    def can_run(cls, agent_name: str, memory: JudgeMemory) -> bool:
        required = cls.RULES.get(agent_name, [])
        for key in required:
            if memory.get_context(key) is None:
                return False
        return True
