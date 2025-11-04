from langchain_openai import ChatOpenAI
from backend.utils.trace_logger import log_agent_trace
from typing import Dict, Any

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

def plan_week(state: Dict[str, Any]) -> Dict[str, Any]:
    """Planner agent: Creates a detailed weekly plan based on advice."""
    advice = state["advice"]
    todos = state["todos"]
    run_id = state.get("run_id", "")
    
    prompt = f"""Create a detailed weekly plan based on this advice:
{advice}

Original tasks:
{chr(10).join(f"- {todo}" for todo in todos)}

Provide a structured weekly plan with specific actions and timelines."""
    
    response = llm.invoke(prompt)
    plan_content = response.content if hasattr(response, 'content') else str(response)
    
    state["plan"] = plan_content
    log_agent_trace("planner", {"advice": advice, "todos": todos}, {"plan": plan_content}, run_id)
    
    return state
