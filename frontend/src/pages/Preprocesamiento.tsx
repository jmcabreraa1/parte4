import { useMemo } from "react";

import { ConsultaForm } from "../components/ConsultaForm";
import { ResultadosPanel } from "../components/ResultadosPanel";
import { MetricasCard } from "../components/MetricasCard";
import { LogsTable } from "../components/LogsTable";
import { usePreprocesamiento } from "../hooks/usePreprocesamiento";

export function PreprocesamientoPage() {
  const { mutate, data, isPending, history } = usePreprocesamiento();

  const metricaActual = useMemo(() => {
    if (!data) return undefined;
    return {
      cacheHit: data.cache_hit,
      procesamientoMs: data.procesamiento_ms,
      memoriaMb: data.memoria_mb,
      advertencias: data.advertencias ?? [],
    };
  }, [data]);

  return (
    <main className="container grid" style={{ gap: "2rem" }}>
      <header>
        <h1>Preprocesamiento de Consultas Médicas</h1>
        <p>
          Envía una consulta para validar el flujo de normalización, tokenización y caching. El servicio debe responder por
          debajo de 500 ms (p95) y consumir menos de 50 MB.
        </p>
      </header>

      <section className="card">
        <ConsultaForm onSubmit={mutate} loading={isPending} />
      </section>

      <section className="grid grid-2">
        <div className="card">
          <ResultadosPanel response={data} loading={isPending} />
        </div>
        <div className="card">
          <MetricasCard metrica={metricaActual} historia={history} />
        </div>
      </section>

      <section className="card">
        <LogsTable historia={history} />
      </section>
    </main>
  );
}

