import { useEffect, useState } from "react";
import api from "./api";

export default function App() {
  const [feed, setFeed] = useState([]);
  const [leaders, setLeaders] = useState([]);

  useEffect(() => {
    api.get("feed/").then(res => setFeed(res.data));
    api.get("leaderboard/").then(res => setLeaders(res.data));
  }, []);

  return (
    <div style={{ padding: 20 }}>
      <h2>Community Feed</h2>
      {feed.map(p => (
        <div key={p.id}>
          <p>{p.content}</p>
        </div>
      ))}

      <h2>Leaderboard (24h)</h2>
      {leaders.map(l => (
        <p key={l.user}>{l.user} — {l.karma}</p>
      ))}
    </div>
  );
}
