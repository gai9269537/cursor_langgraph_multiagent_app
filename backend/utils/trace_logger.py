from backend.db import SessionLocal, AgentTrace
import json
import uuid

def log_agent_trace(agent_name: str, input_data: dict, output_data: dict, run_id: str = None) -> str:
    """Log agent trace to database with proper run_id tracking."""
    db = SessionLocal()
    try:
        if run_id is None:
            run_id = str(uuid.uuid4())
        
        trace = AgentTrace(
            run_id=run_id,
            agent_name=agent_name,
            input_data=json.dumps(input_data, ensure_ascii=False, indent=2),
            output_data=json.dumps(output_data, ensure_ascii=False, indent=2)
        )
        db.add(trace)
        db.commit()
        return run_id
    except Exception as e:
        db.rollback()
        print(f"Error logging trace: {e}")
        return run_id or str(uuid.uuid4())
    finally:
        db.close()
