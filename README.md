🚀 Code Review Workflow Engine (FastAPI)

A lightweight workflow automation engine built with FastAPI, designed to run multi-step graph-based flows with shared state, tools, and logs.

This project includes a sample workflow: a Code Review Mini-Agent that analyzes Python code, detects issues, evaluates complexity, and iteratively improves the quality score until a target threshold is reached.

⭐ Features

🔗 Graph-based workflow engine (nodes, edges, shared state)

🧩 Reusable tool registry (code smell detection, complexity analysis, etc.)

🔁 Looping support until quality threshold is met

⚡ FastAPI Backend with interactive Swagger UI

📝 Execution logs for every step in the workflow

🧱 Clean, modular architecture

📁 Project Structure
app/
├── main.py                        # FastAPI application and API routes
├── engine/
│   └── graph_engine.py            # Core GraphEngine implementation
├── workflows/
│   └── code_review_workflow.py    # Sample workflow definitions
├── registry/
│   └── tools.py                   # Reusable tool functions
└── models/
    └── schemas.py                 # Pydantic models for requests/responses

requirements.txt                   # Dependencies
README.md                          # Documentation

🔧 Installation
1️⃣ Clone the repository
git clone https://github.com/yourusername/your-repo-name.git
cd your-repo-name

2️⃣ Create a virtual environment (recommended)
python -m venv venv


Activate:

Windows

.\venv\Scripts\Activate.ps1


Mac/Linux

source venv/bin/activate

3️⃣ Install dependencies
pip install -r requirements.txt

▶️ Running the Server
python -m uvicorn app.main:app --reload


API Docs:
👉 http://127.0.0.1:8000/docs

(Open in browser to test endpoints interactively)

🌐 API Endpoints
Method	Endpoint	Description
POST	/graph/create	Create a new workflow graph
POST	/graph/run	Run a workflow with initial state
GET	/graph/state/{run_id}	Get the current state + logs
🧠 Sample Workflow: Code Review Mini-Agent

This workflow performs:

Extract functions from Python code

Analyze complexity

Detect common issues (prints, TODOs, unused code)

Suggest improvements

Loop until quality_score >= threshold

Example input:

{
  "graph_id": "<your_graph_id>",
  "initial_state": {
    "code": "print('Hello')\n# TODO improve\nfor i in range(5): pass",
    "threshold": 7
  }
}

🧪 How to Test
1️⃣ Create a workflow

Use /graph/create → copy the returned graph_id.

2️⃣ Run the workflow

Use /graph/run → provide your initial code and threshold.

3️⃣ Check the state

Call:
GET /graph/state/{run_id}
to see:

Current state

Logs

Quality score

Suggested improvements

🚀 Possible Future Improvements

Async workflow execution

Real-time WebSocket log streaming

Persistent graph/run storage (SQLite/Postgres)

Conditional branching

Unit tests & validation