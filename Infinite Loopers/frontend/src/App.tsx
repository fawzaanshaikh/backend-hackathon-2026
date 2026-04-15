import { useEffect, useState } from "react";
import axios from "axios";

function App() {
  const [data, setData] = useState([]);
  const [goal, setGoal] = useState("");
  const [niche, setNiche] = useState("");

  const [loading, setLoading] = useState(false);

  useEffect(() => {
    axios
      .get("http://localhost:8000/content-ideas")
      .then((res) => setData(res.data))
      .catch((err) => console.log(err));
  }, []);

  const generateIdeas = async () => {
    if (!goal || !niche) return alert("Enter both fields");
    setLoading(true)
    try {
      const res = await axios.post(
        "http://localhost:8000/content-ideas",
        null,
        {
          params: { niche, goal },
        }
      );

      setData((prev) => [...res.data.ideas, ...prev]);

      setGoal("");
      setNiche("");
    } catch (err) {
      console.log(err);
    }finally {
      setLoading(false);
    }
  };

  return (
    <div
      style={{
        padding: "40px",
        fontFamily: "Arial, sans-serif",
        backgroundColor: "#f5f7fa",
        minHeight: "100vh",
      }}
    >
      <div style={{ marginBottom: "20px", display: "flex", gap: "10px" }}>
        <input
          type="text"
          placeholder="Enter niche (e.g. Fitness)"
          value={niche}
          onChange={(e) => setNiche(e.target.value)}
          style={{
            padding: "5px",
            borderRadius: "8px",
            border: "1px solid",
            flex: 1,
          }}
        />

        <input
          type="text"
          placeholder="Enter goal (e.g. increase engagement)"
          value={goal}
          onChange={(e) => setGoal(e.target.value)}
          style={{
           padding: "5px",
            borderRadius: "8px",
            border: "1px solid",
            flex: 1,
          }}
        />

        <button
          onClick={generateIdeas}
          style={{
            padding: "10px 16px",
            backgroundColor: "#007bff",
            color: "white",
            border: "none",
            borderRadius: "8px",
            cursor: "pointer",
          }}
        >

          {loading ? "Generating..." : "Generate"}
        </button>
      </div>
{loading && (
        <p style={{ textAlign: "center", marginBottom: "10px" }}>
          ⏳ Generating ideas...
        </p>
      )}
      <h1 style={{ textAlign: "center", marginBottom: "30px" }}>
        🚀 Content Ideas
      </h1>

      <div>
        {data.map((item, id) => (
          <div
            key={id}
            style={{
              background: "white",
              padding: "20px",
              borderRadius: "12px",
              marginTop: "10px",
              boxShadow: "0 2px 6px rgba(0,0,0,0.1)",
            }}
          >
            <h2 style={{ fontSize: "18px", marginBottom: "10px" }}>
              {item.title}
            </h2>

            <p style={{ fontSize: "14px", color: "#555", marginBottom: "8px" }}>
              📌 {item.format}
            </p>

            <p style={{ fontSize: "14px", color: "#333" }}>
              {item.hook}
            </p>
          </div>
        ))}
      </div>
    </div>
  );
}

export default App;