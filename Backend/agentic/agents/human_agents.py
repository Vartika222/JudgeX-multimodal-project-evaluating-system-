class UIUXAgent:
    NAME = "UIUXAgent"

    def run(self, memory):
        score = memory.get_human_scores().get(self.NAME)
        if not score:
            memory.add_warning("UI/UX score missing")
            return
        memory.add_agent_output(self.NAME, {
            "score": score["score"] * 5,
            "confidence": score["confidence"]
        })


class InnovationAgent:
    NAME = "InnovationAgent"

    def run(self, memory):
        score = memory.get_human_scores().get(self.NAME)
        if not score:
            memory.add_warning("Innovation score missing")
            return
        memory.add_agent_output(self.NAME, {
            "score": score["score"] * 5,
            "confidence": score["confidence"]
        })
