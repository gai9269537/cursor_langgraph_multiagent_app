import React, { useState, useEffect } from "react";

const API_BASE = process.env.REACT_APP_API_URL || "http://localhost:8000";

export default function AgentDashboard() {
  const [traces, setTraces] = useState([]);
  const [runId, setRunId] = useState("");
  const [runs, setRuns] = useState([]);
  const [todos, setTodos] = useState("");
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);

  // Fetch all runs
  useEffect(() => {
    fetch(`${API_BASE}/runs`)
      .then(res => res.json())
      .then(data => {
        setRuns(data);
        if (data.length > 0 && !runId) {
          setRunId(data[0]);
        }
      })
      .catch(err => console.error("Error fetching runs:", err));
  }, []);

  // Fetch traces for selected run
  useEffect(() => {
    if (runId) {
      fetch(`${API_BASE}/traces?run_id=${runId}`)
        .then(res => res.json())
        .then(setTraces)
        .catch(err => console.error("Error fetching traces:", err));
    }
  }, [runId]);

  const handleRun = async () => {
    if (!todos.trim()) return;
    
    const todoList = todos.split('\n').filter(t => t.trim());
    setLoading(true);
    setResult(null);
    
    try {
      const response = await fetch(`${API_BASE}/run`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ todos: todoList })
      });
      
      const data = await response.json();
      setResult(data);
      
      // Refresh runs and select the new run
      const runsResponse = await fetch(`${API_BASE}/runs`);
      const newRuns = await runsResponse.json();
      setRuns(newRuns);
      if (data.run_id) {
        setRunId(data.run_id);
      }
    } catch (err) {
      console.error("Error running agents:", err);
      alert("Error: " + err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ padding: "2rem", fontFamily: "Inter, sans-serif", maxWidth: "1200px", margin: "0 auto" }}>
      <h1>🧠 Cursor 2.0 Multi-Agent Observability Console</h1>
      
      <div style={{ marginBottom: "2rem", padding: "1.5rem", background: "#f8f9fa", borderRadius: "8px" }}>
        <h3>🚀 Run New Agent Pipeline</h3>
        <textarea
          value={todos}
          onChange={(e) => setTodos(e.target.value)}
          placeholder="Enter tasks (one per line):&#10;Buy milk&#10;Plan trip&#10;Write report"
          style={{ width: "100%", minHeight: "100px", padding: "0.5rem", marginBottom: "1rem", fontFamily: "monospace" }}
        />
        <button
          onClick={handleRun}
          disabled={loading || !todos.trim()}
          style={{
            padding: "0.75rem 1.5rem",
            background: loading ? "#ccc" : "#007bff",
            color: "white",
            border: "none",
            borderRadius: "4px",
            cursor: loading ? "not-allowed" : "pointer",
            fontSize: "1rem"
          }}
        >
          {loading ? "Running..." : "Run Agents"}
        </button>
        
        {result && (
          <div style={{ marginTop: "1rem", padding: "1rem", background: "#d4edda", borderRadius: "4px" }}>
            <strong>✅ Run completed!</strong>
            <p>Run ID: {result.run_id}</p>
            {result.result?.plan && (
              <details style={{ marginTop: "0.5rem" }}>
                <summary style={{ cursor: "pointer" }}>View Plan</summary>
                <pre style={{ marginTop: "0.5rem", whiteSpace: "pre-wrap" }}>{result.result.plan}</pre>
              </details>
            )}
          </div>
        )}
      </div>

      <div style={{ marginBottom: "2rem" }}>
        <h3>📊 Select Run</h3>
        <select
          value={runId}
          onChange={(e) => setRunId(e.target.value)}
          style={{ padding: "0.5rem", minWidth: "300px", fontSize: "1rem" }}
        >
          {runs.length === 0 && <option value="">No runs yet</option>}
          {runs.map((id) => (
            <option key={id} value={id}>{id}</option>
          ))}
        </select>
      </div>

      <div style={{ marginBottom: "2rem" }}>
        <h3>🧩 Agent Graph</h3>
        <img
          src={`${API_BASE}/context/langgraph_todo.png`}
          alt="Agent Graph"
          style={{ maxWidth: "100%", border: "1px solid #ddd", borderRadius: "4px" }}
          onError={(e) => {
            e.target.style.display = "none";
            e.target.nextSibling.style.display = "block";
          }}
        />
        <div style={{ display: "none", padding: "1rem", background: "#f8f9fa", borderRadius: "4px" }}>
          Graph visualization will appear here after first run.
        </div>
      </div>

      <div>
        <h3>📜 Agent Reasoning Trace</h3>
        {traces.length === 0 ? (
          <p>No traces available. Run the agent pipeline first.</p>
        ) : (
          traces.map((t, i) => (
            <div
              key={i}
              style={{
                background: "#f5f5f5",
                padding: "1.5rem",
                marginBottom: "1rem",
                borderRadius: "8px",
                borderLeft: "4px solid #007bff"
              }}
            >
              <div style={{ marginBottom: "0.5rem" }}>
                <strong style={{ fontSize: "1.2rem", color: "#007bff" }}>
                  {t.agent_name?.toUpperCase() || "Unknown Agent"}
                </strong>
                <span style={{ marginLeft: "1rem", color: "#666", fontSize: "0.9rem" }}>
                  {t.timestamp ? new Date(t.timestamp).toLocaleString() : ""}
                </span>
              </div>
              
              <details style={{ marginTop: "1rem" }}>
                <summary style={{ cursor: "pointer", marginBottom: "0.5rem" }}>Input</summary>
                <pre style={{
                  background: "#fff",
                  padding: "1rem",
                  borderRadius: "4px",
                  overflow: "auto",
                  whiteSpace: "pre-wrap"
                }}>
                  {typeof t.input_data === 'string' ? t.input_data : JSON.stringify(t.input_data, null, 2)}
                </pre>
              </details>
              
              <details style={{ marginTop: "0.5rem" }}>
                <summary style={{ cursor: "pointer", marginBottom: "0.5rem" }}>Output</summary>
                <pre style={{
                  background: "#fff",
                  padding: "1rem",
                  borderRadius: "4px",
                  overflow: "auto",
                  whiteSpace: "pre-wrap"
                }}>
                  {typeof t.output_data === 'string' ? t.output_data : JSON.stringify(t.output_data, null, 2)}
                </pre>
              </details>
            </div>
          ))
        )}
      </div>
    </div>
  );
}
