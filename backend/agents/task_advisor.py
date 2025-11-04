from langchain_openai import ChatOpenAI
from backend.utils.trace_logger import log_agent_trace
from typing import Dict, Any

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

def advise_on_tasks(state: Dict[str, Any]) -> Dict[str, Any]:
    """Advisor agent: Provides strategic advice based on the summary."""
    summary = state["summary"]
    run_id = state.get("run_id", "")
    
    prompt = f"""Based on this task summary, provide strategic advice:
{summary}

Give practical, actionable advice on how to approach these tasks effectively."""
    
    response = llm.invoke(prompt)
    advice_content = response.content if hasattr(response, 'content') else str(response)
    
    state["advice"] = advice_content
    log_agent_trace("advisor", {"summary": summary}, {"advice": advice_content}, run_id)
    
    return state
