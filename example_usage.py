#!/usr/bin/env python3
"""
Example script demonstrating how to use the Cursor 2.0 Multi-Agent System.

This script shows how to:
1. Run the multi-agent pipeline via API
2. Retrieve and display agent traces
3. View the results

Prerequisites:
- Backend server running on http://localhost:8000
- OpenAI API key set in environment variable OPENAI_API_KEY
"""

import requests
import json
import time
from typing import List, Dict

API_BASE = "http://localhost:8000"

def run_agents(todos: List[str]) -> Dict:
    """Run the multi-agent pipeline with a list of todos."""
    print(f"🚀 Running agents with tasks: {todos}")
    
    response = requests.post(
        f"{API_BASE}/run",
        json={"todos": todos}
    )
    response.raise_for_status()
    
    result = response.json()
    print(f"✅ Run completed! Run ID: {result['run_id']}\n")
    
    return result

def get_traces(run_id: str) -> List[Dict]:
    """Get agent traces for a specific run."""
    response = requests.get(f"{API_BASE}/traces", params={"run_id": run_id})
    response.raise_for_status()
    return response.json()

def display_traces(traces: List[Dict]):
    """Display agent traces in a readable format."""
    print("📜 Agent Reasoning Trace\n")
    print("=" * 80)
    
    for i, trace in enumerate(traces, 1):
        agent_name = trace['agent_name'].upper()
        timestamp = trace.get('timestamp', 'N/A')
        
        print(f"\n[{i}] {agent_name} Agent")
        print(f"    Timestamp: {timestamp}")
        
        # Parse JSON strings if needed
        try:
            input_data = json.loads(trace['input_data']) if isinstance(trace['input_data'], str) else trace['input_data']
            output_data = json.loads(trace['output_data']) if isinstance(trace['output_data'], str) else trace['output_data']
        except:
            input_data = trace['input_data']
            output_data = trace['output_data']
        
        print(f"\n    Input:")
        print(f"    {json.dumps(input_data, indent=6)}")
        
        print(f"\n    Output:")
        # Truncate long outputs
        output_str = json.dumps(output_data, indent=6) if isinstance(output_data, dict) else str(output_data)
        if len(output_str) > 500:
            print(f"    {output_str[:500]}...")
        else:
            print(f"    {output_str}")
        
        print("-" * 80)

def main():
    """Main example function."""
    print("🧠 Cursor 2.0 Multi-Agent System - Example Usage\n")
    print("=" * 80)
    
    # Example tasks
    todos = [
        "Buy groceries for the week",
        "Plan a weekend trip to the mountains",
        "Complete the quarterly report",
        "Schedule team meeting"
    ]
    
    try:
        # Check if backend is running
        health_response = requests.get(f"{API_BASE}/health")
        health_response.raise_for_status()
        print("✅ Backend is running\n")
    except requests.exceptions.ConnectionError:
        print("❌ Error: Backend server is not running!")
        print("   Please start the backend with: uvicorn backend.main:app --reload")
        return
    except Exception as e:
        print(f"❌ Error checking backend: {e}")
        return
    
    # Run the agents
    try:
        result = run_agents(todos)
        run_id = result['run_id']
        
        # Wait a moment for traces to be written
        time.sleep(1)
        
        # Get and display traces
        traces = get_traces(run_id)
        display_traces(traces)
        
        # Display final result
        if result.get('result', {}).get('plan'):
            print("\n" + "=" * 80)
            print("\n📋 Final Plan:")
            print(result['result']['plan'])
        
    except requests.exceptions.HTTPError as e:
        print(f"❌ HTTP Error: {e}")
        if hasattr(e.response, 'text'):
            print(f"   Response: {e.response.text}")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()

