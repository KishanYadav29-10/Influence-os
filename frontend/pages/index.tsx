import { useState } from "react";

export default function Home() {
  const [profession, setProfession] = useState("AI Engineer");
  const [industry, setIndustry] = useState("Technology");
  const [tone, setTone] = useState("professional");
  const [theme, setTheme] = useState("");
  const [loading, setLoading] = useState(false);
  const [post, setPost] = useState("");
  const [postId, setPostId] = useState<number | null>(null);
  const [scheduleAt, setScheduleAt] = useState("");

  const backend =
    process.env.NEXT_PUBLIC_API_BASE || "http://127.0.0.1:8000";

  const generate = async () => {
    setLoading(true);
    setPost("");
    try {
      const res = await fetch(`${backend}/content/generate`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ profession, industry, tone, theme: theme || null }),
      });
      const data = await res.json();
      if (data.status === "success") {
        setPost(data.post);
        setPostId(data.post_id);
      } else {
        setPost("Error generating post.");
      }
    } catch (e: any) {
      setPost(e.message || "Request failed");
    } finally {
      setLoading(false);
    }
  };

  const schedule = async () => {
    if (!postId || !scheduleAt) return alert("Generate a post and pick a time");
    const res = await fetch(`${backend}/schedule/add`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ post_id: postId, scheduled_at: scheduleAt }),
    });
    const data = await res.json();
    alert(JSON.stringify(data, null, 2));
  };

  const startPoller = async () => {
    await fetch(`${backend}/schedule/start-poller`, { method: "POST" });
    alert("Background poller started (local dev)");
  };

  return (
    <main style={{ maxWidth: 760, margin: "2rem auto", padding: "1rem" }}>
      <h1 style={{ marginBottom: 12 }}>Influence OS – MVP</h1>
      <div style={{ display: "grid", gap: 8 }}>
        <label>
          Profession
          <input value={profession} onChange={e => setProfession(e.target.value)} />
        </label>
        <label>
          Industry
          <input value={industry} onChange={e => setIndustry(e.target.value)} />
        </label>
        <label>
          Tone
          <select value={tone} onChange={e => setTone(e.target.value)}>
            <option value="professional">professional</option>
            <option value="casual">casual</option>
            <option value="storytelling">storytelling</option>
            <option value="analytical">analytical</option>
          </select>
        </label>
        <label>
          Optional Theme/Topic
          <input value={theme} onChange={e => setTheme(e.target.value)} placeholder="e.g., AI agent use-cases" />
        </label>
        <button onClick={generate} disabled={loading}>
          {loading ? "Generating..." : "Generate LinkedIn Post"}
        </button>
      </div>

      {post && (
        <section style={{ marginTop: 24 }}>
          <h2>Draft</h2>
          <pre style={{ whiteSpace: "pre-wrap", background: "#f4f4f4", padding: 12 }}>{post}</pre>

          <div style={{ marginTop: 12 }}>
            <label>
              Schedule at (ISO):
              <input
                type="datetime-local"
                onChange={(e) => setScheduleAt(e.target.value ? new Date(e.target.value).toISOString() : "")}
              />
            </label>
            <button onClick={schedule} style={{ marginLeft: 8 }}>Schedule</button>
            <button onClick={startPoller} style={{ marginLeft: 8 }}>Start Poller</button>
          </div>
        </section>
      )}
    </main>
  );
}
