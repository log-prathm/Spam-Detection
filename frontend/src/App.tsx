import { useState } from "react";

function App() {
  const [text, setText] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  async function checkSpam() {
    if (!text.trim()) {
      setError("Please enter a message");
      return;
    }

    setLoading(true);
    setError(null);
    setResult(null);

    try {
      const response = await fetch("http://localhost:8000/predict", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ text }),
      });

      if (!response.ok) {
        throw new Error("Server error");
      }

      const data = await response.json();
      setResult(data.status);
    } catch (err) {
      setError("Failed to connect to backend ");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div style={styles.container}>
      <h1>Spam Message Detector</h1>

      <textarea
        style={styles.textarea}
        rows={5}
        placeholder="Enter message here..."
        value={text}
        onChange={(e) => setText(e.target.value)}
      />

      <button style={styles.button} onClick={checkSpam}>
        {loading ? "Checking..." : "Check Spam"}
      </button>

      {result && (
        <div
          style={{
            ...styles.result,
            color: result === "Spam" ? "red" : "green",
          }}
        >
          Result: {result}
        </div>
      )}

      {error && <div style={styles.error}>{error}</div>}
    </div>
  );
}

const styles = {
  container: {
    maxWidth: "500px",
    margin: "60px auto",
    textAlign: "center",
    fontFamily: "sans-serif",
  },
  textarea: {
    width: "100%",
    padding: "10px",
    fontSize: "16px",
    marginBottom: "15px",
  },
  button: {
    padding: "10px 25px",
    fontSize: "16px",
    cursor: "pointer",
  },
  result: {
    marginTop: "20px",
    fontSize: "20px",
    fontWeight: "bold",
  },
  error: {
    marginTop: "15px",
    color: "darkred",
  },
};

export default App;
