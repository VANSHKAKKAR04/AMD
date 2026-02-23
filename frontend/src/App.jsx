import React, { useState } from "react";
import LiveConsole from "./components/LiveConsole";
import Dashboard from "./components/Dashboard";

export default function App() {
  const [sessionId, setSessionId] = useState(null);

  return (
    <div className="min-h-screen bg-gray-100 p-6">
      <header className="mb-6">
        <h1 className="text-2xl font-bold">RedSling AI Dashboard</h1>
      </header>
      <main className="grid grid-cols-3 gap-6">
        <section className="col-span-2">
          <LiveConsole sessionId={sessionId} setSessionId={setSessionId} />
        </section>
        <aside className="col-span-1">
          <Dashboard sessionId={sessionId} />
        </aside>
      </main>
    </div>
  );
}
