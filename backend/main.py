from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Optional
from backend.db import SessionLocal, AgentTrace
from backend.agents.orchestrator import run_graph
from fastapi.staticfiles import StaticFiles
import os

app = FastAPI(title="Cursor 2.0 Multi-Agent System", version="2.0.0")

# CORS middleware for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create context directory if it doesn't exist
os.makedirs("context", exist_ok=True)

# Mount static files for graph visualization
app.mount("/context", StaticFiles(directory="context"), name="context")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class TodoRequest(BaseModel):
    todos: List[str]

@app.get("/")
def root():
    return {
        "message": "Cursor 2.0 Multi-Agent LangGraph API",
        "version": "2.0.0",
        "endpoints": {
            "POST /run": "Run multi-agent pipeline with todos",
            "GET /traces": "Get agent traces (optional run_id query param)",
            "GET /health": "Health check"
        }
    }

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/run")
def run_todos(request: TodoRequest):
    """Run the multi-agent pipeline with a list of todos."""
    try:
        if not request.todos:
            raise HTTPException(status_code=400, detail="Todos list cannot be empty")
        
        result = run_graph(request.todos)
        return JSONResponse(content=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error running agents: {str(e)}")

@app.get("/traces")
def get_traces(run_id: Optional[str] = None, db: Session = Depends(get_db)):
    """Get agent traces, optionally filtered by run_id."""
    try:
        query = db.query(AgentTrace)
        if run_id:
            query = query.filter(AgentTrace.run_id == run_id)
        
        traces = query.order_by(AgentTrace.timestamp).all()
        
        # Convert to dict format for JSON serialization
        return [
            {
                "id": trace.id,
                "run_id": trace.run_id,
                "agent_name": trace.agent_name,
                "input_data": trace.input_data,
                "output_data": trace.output_data,
                "timestamp": trace.timestamp.isoformat() if trace.timestamp else None
            }
            for trace in traces
        ]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching traces: {str(e)}")

@app.get("/runs")
def get_runs(db: Session = Depends(get_db)):
    """Get all unique run IDs."""
    try:
        runs = db.query(AgentTrace.run_id).distinct().all()
        return [run_id[0] for run_id in runs]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching runs: {str(e)}")
