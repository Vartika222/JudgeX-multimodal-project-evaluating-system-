class RouterAgent:
    """
    Decides which agents should run based on available context.
    """

    def route(self, memory):
        routes = []

        if memory.get_context("repo"):
            routes += ["ArchitectureAgent", "CodeQualityAgent", "AlignmentAgent"]

        if memory.get_context("ppt"):
            routes.append("PPTAgent")

        if memory.get_context("form"):
            routes.append("TeamAgent")

        memory.log_routing(f"Agents selected: {routes}")
        return routes
