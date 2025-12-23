from agentic.memory import JudgeMemory
from agentic.agents.router_agent import RouterAgent
from agentic.agents.meta_judge import MetaJudgeAgent

# Automated agents
from agentic.agents.architecture_agent import ArchitectureAgent
from agentic.agents.code_agent import CodeQualityAgent
from agentic.agents.alignment_agent import AlignmentAgent
from agentic.agents.ppt_agent import PPTAgent
from agentic.agents.teamwork_agent import TeamAgent

# Human-input agents
from agentic.agents.human_agents import UIUXAgent, InnovationAgent


AGENT_REGISTRY = {
    "ArchitectureAgent": ArchitectureAgent(),
    "CodeQualityAgent": CodeQualityAgent(),
    "AlignmentAgent": AlignmentAgent(),
    "PPTAgent": PPTAgent(),
    "TeamAgent": TeamAgent(),
    "UIUXAgent": UIUXAgent(),
    "InnovationAgent": InnovationAgent(),
}


class AgentOrchestrator:
    """
    Orchestrates dynamic agent execution and final judgement.
    """

    def __init__(self, persona: str):
        self.router = RouterAgent()
        self.meta_judge = MetaJudgeAgent(persona)

    def run(self, input_context: dict, human_inputs: dict | None = None):
        memory = JudgeMemory()

        # -----------------------------
        # Load input context
        # -----------------------------
        for key, value in input_context.items():
            memory.add_context(key, value)

        # -----------------------------
        # Load human inputs
        # -----------------------------
        if human_inputs:
            for agent_name, grade in human_inputs.items():
                memory.add_human_score(agent_name, grade)

        # -----------------------------
        # Dynamic routing
        # -----------------------------
        agents_to_run = self.router.route(memory)

        # -----------------------------
        # Run automated agents
        # -----------------------------
        for agent_name in agents_to_run:
            agent = AGENT_REGISTRY.get(agent_name)
            if not agent:
                memory.add_warning(f"Unknown agent routed: {agent_name}")
                continue

            output = agent.run(memory)
            if output:
                memory.add_agent_output(agent_name, output)

        # -----------------------------
        # Run human-input agents
        # -----------------------------
        for human_agent in ("UIUXAgent", "InnovationAgent"):
            agent = AGENT_REGISTRY.get(human_agent)
            if agent:
                agent.run(memory)

        # -----------------------------
        # Final decision
        # -----------------------------
        return self.meta_judge.run(memory)
