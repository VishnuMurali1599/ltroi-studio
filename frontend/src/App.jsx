import { useState } from "react";

function App() {

  const [backendStatus, setBackendStatus] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const API_URL =
    import.meta.env.VITE_API_BASE_URL;

  async function checkBackend() {

    setLoading(true);
    setError(null);
    setBackendStatus(null);

    try {

      const response = await fetch(
        `${API_URL}/api/v1/health`
      );

      if (!response.ok) {
        throw new Error("Backend request failed");
      }

      const data = await response.json();

      setBackendStatus(data);

    } catch (err) {

      setError(err.message);

    } finally {

      setLoading(false);

    }
  }

  return (
    <div style={{ padding: "40px", fontFamily: "Arial" }}>

      <h1>LTROI Studio</h1>

      <p>Agentic AI Marketing Analytics Platform</p>

      <button onClick={checkBackend} disabled={loading}>
        {loading ? "Checking..." : "Connect to Backend"}
      </button>

      {backendStatus && (
        <div>
          <h3>Backend Connection Successful</h3>
          <pre>{JSON.stringify(backendStatus, null, 2)}</pre>
        </div>
      )}

      {error && (
        <p style={{ color: "red" }}>
          Error: {error}
        </p>
      )}

    </div>
  );
}

export default App;