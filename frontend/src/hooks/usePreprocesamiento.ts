import { useMutation } from "@tanstack/react-query";
import { useState } from "react";

import { preprocesarConsulta, type ConsultaPayload, type ConsultaResponse } from "../services/api";

type HistoriaEntry = {
  cacheHit: boolean;
  procesamientoMs: number;
  memoriaMb: number;
  advertencias: string[];
  timestamp: string;
};

export function usePreprocesamiento() {
  const [history, setHistory] = useState<HistoriaEntry[]>([]);

  const mutation = useMutation({
    mutationFn: (payload: ConsultaPayload) => preprocesarConsulta(payload),
    onSuccess: (data: ConsultaResponse) => {
      setHistory((prev) => {
        const entry: HistoriaEntry = {
          cacheHit: data.cache_hit,
          procesamientoMs: data.procesamiento_ms,
          memoriaMb: data.memoria_mb,
          advertencias: data.advertencias ?? [],
          timestamp: new Date().toISOString(),
        };
        const next = [entry, ...prev];
        return next.slice(0, 10);
      });
    },
  });

  return {
    mutate: mutation.mutate,
    data: mutation.data,
    isPending: mutation.isPending,
    history,
  };
}

