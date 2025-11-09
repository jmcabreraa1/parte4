type LogEntry = {
  cacheHit: boolean;
  procesamientoMs: number;
  memoriaMb: number;
  advertencias: string[];
  timestamp: string;
};

type Props = {
  historia: LogEntry[];
};

export function LogsTable({ historia }: Props) {
  if (historia.length === 0) {
    return <p>Aún no hay logs recientes.</p>;
  }

  return (
    <div style={{ maxHeight: "240px", overflowY: "auto" }}>
      <table style={{ width: "100%", borderCollapse: "collapse" }}>
        <thead>
          <tr>
            <th>Timestamp</th>
            <th>Cache</th>
            <th>Latencia (ms)</th>
            <th>Memoria (MB)</th>
            <th>Advertencias</th>
          </tr>
        </thead>
        <tbody>
          {historia.map((log, idx) => (
            <tr key={`${log.timestamp}-${idx}`}>
              <td>{log.timestamp}</td>
              <td>{log.cacheHit ? "HIT" : "MISS"}</td>
              <td>{log.procesamientoMs.toFixed(2)}</td>
              <td>{log.memoriaMb.toFixed(2)}</td>
              <td>{log.advertencias.join(", ") || "N/A"}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

