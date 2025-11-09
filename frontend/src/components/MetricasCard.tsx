import { ResponsiveContainer, LineChart, Line, XAxis, YAxis, Tooltip } from "recharts";

type Metrica = {
  cacheHit: boolean;
  procesamientoMs: number;
  memoriaMb: number;
  advertencias: string[];
};

type Props = {
  metrica: Metrica | undefined;
  historia: Metrica[]; // últimos N hits
};

export function MetricasCard({ metrica, historia }: Props) {
  return (
    <div className="grid" style={{ gap: "1rem" }}>
      <div>
        <h2>Métricas</h2>
        {metrica ? (
          <ul>
            <li>
              Latencia: <strong>{metrica.procesamientoMs.toFixed(2)} ms</strong>
            </li>
            <li>
              Memoria: <strong>{metrica.memoriaMb.toFixed(2)} MB</strong>
            </li>
            <li>Cache: {metrica.cacheHit ? "HIT" : "MISS"}</li>
            <li>Advertencias: {metrica.advertencias.length || "N/A"}</li>
          </ul>
        ) : (
          <p>Sin métricas aún.</p>
        )}
      </div>

      <div style={{ width: "100%", height: 200 }}>
        <ResponsiveContainer>
          <LineChart data={historia.map((item, index) => ({ index, procesamiento: item.procesamientoMs }))}>
            <XAxis dataKey="index" hide />
            <YAxis unit="ms" />
            <Tooltip />
            <Line type="monotone" dataKey="procesamiento" stroke="#1d4ed8" strokeWidth={2} dot />
          </LineChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}

