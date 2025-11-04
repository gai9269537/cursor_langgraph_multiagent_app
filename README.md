# Cursor 2.0 Multi-Agent LangGraph App

## 🚀 Overview
This app demonstrates a **multi-agent system** built using **LangGraph**, **FastAPI**, and **React**,
designed to showcase **Cursor 2.0's multi-agent capabilities**.

### Agent Pipeline Flow
**Summarizer** → **Advisor** → **Planner**

Each agent processes the output from the previous agent, creating a collaborative reasoning chain.

## 🎯 Using with Cursor 2.0

### Cursor 2.0 Multi-Agent Features
This codebase is designed to work seamlessly with Cursor 2.0's multi-agent capabilities:

1. **Multi-Agent Chat**: Use Cursor 2.0's chat with multiple agents to:
   - Understand the codebase structure
   - Debug agent interactions
   - Improve agent prompts
   - Add new agents to the pipeline

2. **Code Editing**: Cursor 2.0 can:
   - Modify agent behavior across multiple files
   - Update the LangGraph workflow
   - Add new agent nodes
   - Improve error handling

3. **Context Awareness**: Cursor 2.0 understands:
   - The agent state flow (TypedDict)
   - Database schema for traces
   - API endpoints and their usage
   - Frontend-backend integration

### Example Cursor 2.0 Workflows

**Ask Cursor 2.0:**
- "Add a new agent that validates the plan before returning"
- "Improve the summarizer prompt to be more concise"
- "Add error handling for OpenAI API failures"
- "Create a new endpoint to get agent performance metrics"

## 🧩 Setup Instructions

### Prerequisites
- Python 3.9+
- Node.js 16+
- OpenAI API key (set as environment variable `OPENAI_API_KEY`)

### 1. Backend Setup
```bash
cd backend
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip3 install -r requirements.txt
```

**Set your OpenAI API key:**
```bash
export OPENAI_API_KEY="use openai key for gai926@gmail"  
# On Windows: set OPENAI_API_KEY=your-api-key-here
```

**Run the backend (from project root):**
```bash
# Make sure you're in the project root directory (not inside backend/)
cd ..  # Go back to project root if you're in backend/
uvicorn backend.main:app --reload
```

**Alternative - Run from backend directory:**
If you prefer to run from inside the `backend` directory, use:
```bash
cd backend
uvicorn main:app --reload --app-dir .
```

Access backend at: http://localhost:8000
- API docs: http://localhost:8000/docs
- Health check: http://localhost:8000/health

### 2. Frontend Setup
```bash
cd frontend
npm install
npm start
```

**If you get npm permission errors:**
```bash
# Option 1: Use the fix script
cd frontend
./fix_npm.sh

# Option 2: Manual fix
npm cache clean --force
sudo chown -R $(whoami) ~/.npm
rm -rf node_modules package-lock.json
npm install
```

Access React app at: http://localhost:3000

### 3. Running the Multi-Agent Pipeline

**Via Frontend UI:**
1. Open http://localhost:3000
2. Enter tasks in the textarea (one per line)
3. Click "Run Agents"
4. View the agent reasoning trace

**Via API:**
```bash
curl -X POST http://localhost:8000/run \
  -H "Content-Type: application/json" \
  -d '{"todos": ["Buy milk", "Plan trip", "Write report"]}'
```

**Via Python:**
```python
import requests

response = requests.post(
    "http://localhost:8000/run",
    json={"todos": ["Buy milk", "Plan trip"]}
)
print(response.json())
```

### 4. Viewing Agent Traces

**Get all runs:**
```bash
curl http://localhost:8000/runs
```

**Get traces for a specific run:**
```bash
curl "http://localhost:8000/traces?run_id=YOUR_RUN_ID"
```

**Via Frontend:**
- Select a run ID from the dropdown
- View detailed input/output for each agent

### 5. Database

Traces are stored in `context/agent_traces.db` (SQLite).

**Inspect with SQLite:**
```bash
sqlite3 context/agent_traces.db
SELECT * FROM agent_traces ORDER BY timestamp DESC LIMIT 10;
```

**Schema:**
- `id`: Primary key
- `run_id`: Unique identifier for each pipeline run
- `agent_name`: Name of the agent (summarizer, advisor, planner)
- `input_data`: JSON input to the agent
- `output_data`: JSON output from the agent
- `timestamp`: When the trace was recorded

## 🏗️ Architecture

### Backend Structure
```
backend/
├── agents/
│   ├── orchestrator.py    # LangGraph workflow definition
│   ├── summarizer.py      # Summarizer agent
│   ├── task_advisor.py    # Advisor agent
│   └── planner.py         # Planner agent
├── utils/
│   └── trace_logger.py    # Database logging
├── db.py                  # SQLAlchemy models
└── main.py                # FastAPI application
```

### Frontend Structure
```
frontend/
├── src/
│   ├── components/
│   │   └── AgentDashboard.jsx  # Main UI component
│   ├── App.js
│   └── index.js
└── public/
    └── index.html
```

## 🔧 Customization

### Adding a New Agent

1. **Create agent file** (`backend/agents/validator.py`):
```python
from langchain_openai import ChatOpenAI
from backend.utils.trace_logger import log_agent_trace
from typing import Dict, Any

llm = ChatOpenAI(model="gpt-4o-mini")

def validate_plan(state: Dict[str, Any]) -> Dict[str, Any]:
    plan = state["plan"]
    # Your validation logic
    validation = llm.invoke(f"Validate this plan: {plan}")
    state["validation"] = validation.content
    log_agent_trace("validator", {"plan": plan}, {"validation": validation.content}, state.get("run_id"))
    return state
```

2. **Update orchestrator.py**:
```python
from backend.agents.validator import validate_plan

# In build_graph():
workflow.add_node("validator", validate_plan)
workflow.add_edge("planner", "validator")
workflow.add_edge("validator", END)
```

3. **Update AgentState TypedDict**:
```python
class AgentState(TypedDict):
    # ... existing fields
    validation: str
```

### Changing Agent Models

Edit the `ChatOpenAI` initialization in each agent file:
```python
llm = ChatOpenAI(model="gpt-4", temperature=0.7)
```

## 🐛 Troubleshooting

**Issue: OpenAI API errors**
- Ensure `OPENAI_API_KEY` is set
- Check your API quota

**Issue: Database errors**
- Ensure `context/` directory exists
- Check file permissions

**Issue: CORS errors**
- Backend CORS is configured for `localhost:3000`
- If using a different port, update `main.py`

**Issue: Frontend can't connect to backend**
- Ensure backend is running on port 8000
- Check `API_BASE` in `AgentDashboard.jsx`

## 📚 Learn More

- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Cursor 2.0 Documentation](https://cursor.sh/docs)

## 🎓 Example Use Cases

1. **Task Planning**: Input multiple tasks, get a structured plan
2. **Content Generation**: Chain agents for content creation workflows
3. **Decision Making**: Use multiple agents for complex reasoning
4. **Code Review**: Adapt agents for code analysis and suggestions

## 📝 License

MIT License - feel free to use this as a starting point for your multi-agent projects!
