import { useState } from "react";

type Props = {
  onSubmit: (payload: { texto: string; idioma: "es" | "en"; fuente?: string; metadata?: Record<string, string> }) => void;
  loading: boolean;
};

const MAX_LENGTH = 4000;

export function ConsultaForm({ onSubmit, loading }: Props) {
  const [texto, setTexto] = useState("");
  const [idioma, setIdioma] = useState<"es" | "en">("es");
  const [fuente, setFuente] = useState("");

  const disabled = loading || texto.trim().length === 0 || texto.length > MAX_LENGTH;

  const handleSubmit = (event: React.FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    if (disabled) return;

    onSubmit({
      texto: texto.trim(),
      idioma,
      fuente: fuente.trim() || undefined,
    });
  };

  return (
    <form className="grid" style={{ gap: "1rem" }} onSubmit={handleSubmit}>
      <div>
        <label htmlFor="consulta">Consulta médica</label>
        <textarea
          id="consulta"
          rows={6}
          value={texto}
          onChange={(event) => setTexto(event.target.value)}
          placeholder="Describe la consulta médica..."
          maxLength={MAX_LENGTH}
          required
          style={{ width: "100%", padding: "0.75rem", borderRadius: "8px", border: "1px solid #cbd5f5" }}
        />
        <small>
          {texto.length}/{MAX_LENGTH} caracteres
        </small>
      </div>

      <div style={{ display: "flex", gap: "1rem", flexWrap: "wrap" }}>
        <div style={{ flex: "1 1 200px" }}>
          <label htmlFor="idioma">Idioma</label>
          <select
            id="idioma"
            value={idioma}
            onChange={(event) => setIdioma(event.target.value as "es" | "en")}
            style={{ width: "100%", padding: "0.5rem", borderRadius: "8px", border: "1px solid #cbd5f5" }}
          >
            <option value="es">Español</option>
            <option value="en">Inglés</option>
          </select>
        </div>

        <div style={{ flex: "1 1 200px" }}>
          <label htmlFor="fuente">Fuente (opcional)</label>
          <input
            id="fuente"
            value={fuente}
            onChange={(event) => setFuente(event.target.value)}
            maxLength={64}
            placeholder="teleconsulta, callcenter..."
            style={{ width: "100%", padding: "0.5rem", borderRadius: "8px", border: "1px solid #cbd5f5" }}
          />
        </div>
      </div>

      <button
        type="submit"
        disabled={disabled}
        style={{
          backgroundColor: disabled ? "#cbd5f5" : "#1d4ed8",
          color: "white",
          border: "none",
          borderRadius: "8px",
          padding: "0.75rem 1.5rem",
          cursor: disabled ? "not-allowed" : "pointer",
        }}
      >
        {loading ? "Procesando..." : "Preprocesar"}
      </button>
    </form>
  );
}

