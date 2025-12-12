from fastapi import FastAPI
from engine.graph_engine import GraphEngine
from models.schemas import RunGraphRequest
from workflows.code_review_workflow import (
    extract_functions,
    check_complexity,
    detect_issues_node,
    suggest_improvements
)

app = FastAPI()
engine = GraphEngine()


@app.post("/graph/create")
def create_graph():
    nodes = {
        "extract": extract_functions,
        "complexity": check_complexity,
        "issues": detect_issues_node,
        "improve": suggest_improvements,
    }

    edges = {
        "extract": "complexity",
        "complexity": "issues",
        "issues": "improve",
        "improve": "improve"  # loop
    }

    graph_id = engine.create_graph(nodes, edges)
    return {"graph_id": graph_id}


@app.post("/graph/run")
def run_graph(req: RunGraphRequest):
    run_id = engine.start_run(req.graph_id, req.initial_state)
    result = engine.execute(run_id)
    return {"run_id": run_id, "result": result}


@app.get("/graph/state/{run_id}")
def get_graph_state(run_id: str):
    return engine.get_state(run_id)
