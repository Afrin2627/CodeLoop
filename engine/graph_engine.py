from typing import Dict, Callable
import uuid


class GraphEngine:
    def __init__(self):
        # All stored graphs
        self.graphs: Dict[str, Dict] = {}
        # All graph runs
        self.runs: Dict[str, Dict] = {}

    def create_graph(self, nodes: Dict[str, Callable], edges: Dict[str, str]):
        graph_id = str(uuid.uuid4())
        self.graphs[graph_id] = {"nodes": nodes, "edges": edges}
        return graph_id

    def start_run(self, graph_id: str, initial_state: Dict):
        run_id = str(uuid.uuid4())
        self.runs[run_id] = {
            "graph_id": graph_id,
            "state": initial_state,
            "log": [],
            "current_node": None,
        }
        return run_id

    def execute(self, run_id: str):
        run = self.runs[run_id]
        graph = self.graphs[run["graph_id"]]

        state = run["state"]
        nodes = graph["nodes"]
        edges = graph["edges"]

        current = list(nodes.keys())[0]  # First node
        run["current_node"] = current

        while current:
            fn = nodes[current]
            run["log"].append(f"Running node: {current}")

            output = fn(state)
            state.update(output)

            if state.get("done", False):
                break

            current = edges.get(current)
            run["current_node"] = current

        return {"state": state, "log": run["log"]}

    def get_state(self, run_id: str):
        return self.runs.get(run_id, {})
