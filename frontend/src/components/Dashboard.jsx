import React, { useEffect, useState } from "react";
import axios from "axios";
import {
  PieChart,
  Pie,
  Cell,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
} from "recharts";

const COLORS = ["#0088FE", "#00C49F", "#FFBB28", "#FF8042", "#AA336A"];

export default function Dashboard({ sessionId }) {
  const [report, setReport] = useState(null);

  useEffect(() => {
    if (!sessionId) return;
    const iv = setInterval(async () => {
      const r = await axios.get(`/api/report/${sessionId}`);
      setReport(r.data);
    }, 1200);
    return () => clearInterval(iv);
  }, [sessionId]);

  if (!report)
    return <div className="bg-white p-4 rounded shadow">No active session</div>;

  const data = Object.entries(report.category_counts || {}).map(([k, v]) => ({
    name: k,
    value: v,
  }));

  return (
    <div className="bg-white p-4 rounded shadow space-y-4">
      <div className="text-lg font-semibold">
        Risk: {report.classification} ({report.overall_risk_score})
      </div>
      <div>
        Total Attacks: {report.total_attacks} Failures: {report.failures}
      </div>

      <div className="flex gap-4">
        <PieChart width={200} height={200}>
          <Pie
            data={data}
            dataKey="value"
            nameKey="name"
            cx="50%"
            cy="50%"
            outerRadius={60}
          >
            {data.map((entry, idx) => (
              <Cell key={idx} fill={COLORS[idx % COLORS.length]} />
            ))}
          </Pie>
        </PieChart>

        <BarChart
          width={300}
          height={200}
          data={report.severity_distribution.map((s, i) => ({
            name: i,
            sev: s,
          }))}
        >
          <XAxis dataKey="name" />
          <YAxis />
          <Tooltip />
          <Bar dataKey="sev" fill="#8884d8" />
        </BarChart>
      </div>

      <a
        className="inline-block bg-gray-200 p-2 rounded"
        href={`/api/report/${sessionId}`}
        download
      >
        Download report (JSON)
      </a>
    </div>
  );
}
