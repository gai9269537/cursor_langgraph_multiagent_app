from typing import TypedDict
from langgraph.graph import StateGraph, END
from backend.agents.summarizer import summarize_tasks
from backend.agents.task_advisor import advise_on_tasks
from backend.agents.planner import plan_week
import os
import uuid

class AgentState(TypedDict):
    todos: list[str]
    summary: str
    advice: str
    plan: str
    run_id: str

def build_graph():
    workflow = StateGraph(AgentState)
    
    # Add nodes
    workflow.add_node("summarizer", summarize_tasks)
    workflow.add_node("advisor", advise_on_tasks)
    workflow.add_node("planner", plan_week)
    
    # Define edges
    workflow.set_entry_point("summarizer")
    workflow.add_edge("summarizer", "advisor")
    workflow.add_edge("advisor", "planner")
    workflow.add_edge("planner", END)
    
    # Create context directory if it doesn't exist
    os.makedirs("context", exist_ok=True)
    
    # Visualize graph (optional - for debugging)
    try:
        graph_viz = workflow.compile()
        print("✅ Agent Graph Structure:")
        print("   Summarizer → Advisor → Planner")
        print("   Graph compiled successfully!")
    except Exception as e:
        print(f"Note: Graph visualization skipped: {e}")
    
    return workflow.compile()

graph = build_graph()

def run_graph(todos: list[str]):
    """Run the multi-agent graph with a list of todos."""
    run_id = str(uuid.uuid4())
    initial_state = AgentState(
        todos=todos,
        summary="",
        advice="",
        plan="",
        run_id=run_id
    )
    result = graph.invoke(initial_state)
    return {"result": result, "run_id": run_id}
