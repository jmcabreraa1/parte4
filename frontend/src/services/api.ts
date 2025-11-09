export type ConsultaPayload = {
  texto: string;
  idioma?: "es" | "en";
  fuente?: string;
  metadata?: Record<string, string>;
};

export type ConsultaResponse = {
  request_id: string;
  cache_hit: boolean;
  procesamiento_ms: number;
  memoria_mb: number;
  normalizacion: {
    lowercased: string;
    sin_tildes: string;
    sin_puntuacion: string;
  };
  tokens: Array<{
    texto: string;
    lemma: string;
    pos: string;
    dep: string;
    inicio: number;
    fin: number;
    es_stopword: boolean;
  }>;
  advertencias?: string[];
};

export async function preprocesarConsulta(payload: ConsultaPayload): Promise<ConsultaResponse> {
  const response = await fetch("/api/v1/consultas/preprocesar", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(payload),
  });

  if (!response.ok) {
    throw new Error("Error procesando consulta");
  }

  return response.json() as Promise<ConsultaResponse>;
}

