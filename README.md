# 📘 CodeLoop
A Lightweight Workflow Engine for Automated Code Review (FastAPI)

CodeLoop is a backend workflow engine built using FastAPI.
It allows defining node-based workflows, connecting them through edges, maintaining shared state, and executing the entire pipeline through API calls.

A sample workflow — Code Review Mini-Agent — is included. It analyzes Python code, calculates complexity, detects issues, and iteratively improves the quality score until a threshold is met.

## ✨ Features

Modular workflow/graph engine

Nodes, edges, shared workflow state

Reusable tool registry

Loop-based execution until a condition is satisfied

Clear, structured execution logs

FastAPI endpoints for:

Creating workflows

Running workflows

Checking workflow state

## 📁 Project Structure
app/
├── main.py                        # FastAPI application
├── engine/
│   └── graph_engine.py            # Core workflow engine
├── workflows/
│   └── code_review_workflow.py    # Sample code review workflow
├── registry/
│   └── tools.py                   # Tool functions for analysis
└── models/
    └── schemas.py                 # Pydantic request/response models

requirements.txt
README.md

## ⚙️ Installation
1. Clone the repository
git clone https://github.com/Afrin2627/CodeLoop.git
cd CodeLoop

2. Create a virtual environment (recommended)
python -m venv venv


Activate:

Windows

.\venv\Scripts\activate


Mac/Linux

source venv/bin/activate

3. Install dependencies
pip install -r requirements.txt

## ▶️ Running the Server
uvicorn app.main:app --reload


Open Swagger UI:
👉 http://127.0.0.1:8000/docs

## 🌐 API Endpoints
Method	Endpoint	Description
POST	/graph/create	Create a new workflow
POST	/graph/run	Run workflow with initial state
GET	/graph/state/{run_id}	Check workflow status & logs
## 🧠 Sample Workflow: Code Review Mini-Agent

The workflow performs:

Extract functions from Python code

Compute code complexity

Detect basic issues

Suggest improvements

Loop until quality_score >= threshold

Example request:
{
  "graph_id": "<id>",
  "initial_state": {
    "code": "print('Hello')\n# TODO improve\nfor i in range(5): pass",
    "threshold": 7
  }
}

## 🧪 How to Test

Create a workflow

Run it with your Python code

Check the state using the returned run_id

The state includes:

Current quality score

Logs for each step

Improvement suggestions

## 🚀 Future Enhancements

Async workflow execution

WebSocket-based live logs

Persistent graph + run storage (SQLite/Postgres)

Conditional branching

Unit tests

## 📄 License

This project is created for educational and internship purposes.
