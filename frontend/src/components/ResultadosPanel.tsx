import type { ConsultaResponse } from "../services/api";

type Props = {
  response: ConsultaResponse | undefined;
  loading: boolean;
};

export function ResultadosPanel({ response, loading }: Props) {
  if (loading) {
    return <p>Procesando consulta...</p>;
  }

  if (!response) {
    return <p>Envía una consulta para ver los resultados de normalización y tokenización.</p>;
  }

  return (
    <div className="grid" style={{ gap: "1rem" }}>
      <div>
        <h2>Normalización</h2>
        <dl>
          <dt>Lowercase</dt>
          <dd>{response.normalizacion.lowercased}</dd>
          <dt>Sin tildes</dt>
          <dd>{response.normalizacion.sin_tildes}</dd>
          <dt>Sin puntuación</dt>
          <dd>{response.normalizacion.sin_puntuacion}</dd>
        </dl>
      </div>

      <div>
        <h2>Tokens ({response.tokens.length})</h2>
        <div style={{ maxHeight: "240px", overflowY: "auto" }}>
          <table style={{ width: "100%", borderCollapse: "collapse" }}>
            <thead>
              <tr>
                <th>Texto</th>
                <th>Lemma</th>
                <th>POS</th>
                <th>Dep</th>
                <th>Offset</th>
              </tr>
            </thead>
            <tbody>
              {response.tokens.map((token) => (
                <tr key={`${token.texto}-${token.inicio}`}>
                  <td>{token.texto}</td>
                  <td>{token.lemma}</td>
                  <td>{token.pos}</td>
                  <td>{token.dep}</td>
                  <td>
                    {token.inicio}-{token.fin}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}

