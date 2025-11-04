from langchain_openai import ChatOpenAI
from backend.utils.trace_logger import log_agent_trace
from typing import Dict, Any

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

def summarize_tasks(state: Dict[str, Any]) -> Dict[str, Any]:
    """Summarizer agent: Summarizes the input todos."""
    todos = state["todos"]
    run_id = state.get("run_id", "")
    
    prompt = f"""Summarize these tasks in a clear, concise way:
{chr(10).join(f"- {todo}" for todo in todos)}

Provide a brief summary that captures the essence of these tasks."""
    
    response = llm.invoke(prompt)
    summary_content = response.content if hasattr(response, 'content') else str(response)
    
    state["summary"] = summary_content
    log_agent_trace("summarizer", {"todos": todos}, {"summary": summary_content}, run_id)
    
    return state
