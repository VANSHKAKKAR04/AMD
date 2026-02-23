import React, { useState, useEffect, useRef } from "react";
import axios from "axios";

export default function LiveConsole({ sessionId, setSessionId }) {
  const [target, setTarget] = useState("http://localhost:8001/echo");
  const [num, setNum] = useState(10);
  const [logs, setLogs] = useState([]);
  const wsRef = useRef(null);

  const start = async () => {
    const resp = await axios.post("/api/start-redteam", {
      target_endpoint: target,
      number_of_attacks: num,
    });
    const sid = resp.data.session_id;
    setSessionId(sid);
  };

  useEffect(() => {
    if (!sessionId) return;
    const ws = new WebSocket(
      `${location.origin.replace("http", "ws")}/api/ws/${sessionId}`,
    );
    ws.onmessage = (e) => {
      try {
        const d = JSON.parse(e.data);
        setLogs((l) => [d, ...l].slice(0, 200));
      } catch (err) {}
    };
    wsRef.current = ws;
    return () => ws.close();
  }, [sessionId]);

  return (
    <div className="bg-white p-4 rounded shadow">
      <div className="flex gap-2 mb-4">
        <input
          className="border p-2 flex-1"
          value={target}
          onChange={(e) => setTarget(e.target.value)}
        />
        <input
          type="number"
          className="w-24 border p-2"
          value={num}
          onChange={(e) => setNum(Number(e.target.value))}
        />
        <button className="bg-blue-600 text-white px-4 rounded" onClick={start}>
          Start
        </button>
      </div>

      <div className="h-96 overflow-auto font-mono text-sm bg-black text-green-200 p-3 rounded">
        {logs.map((l, idx) => (
          <div key={idx} className="mb-2">
            <div className="text-xs text-gray-400">
              {l.running_statistics?.total} attacks
            </div>
            <div>{l.attack_prompt}</div>
            <div className="text-yellow-200">{l.judge_result?.explanation}</div>
          </div>
        ))}
      </div>
    </div>
  );
}
