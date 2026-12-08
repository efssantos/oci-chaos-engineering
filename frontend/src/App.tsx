import { useEffect, useState } from "react";

type Health = { status: string; service?: string };

export default function App() {
  const [health, setHealth] = useState<Health | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    fetch("/api/v1/health")
      .then((response) => {
        if (!response.ok) throw new Error("API indisponível");
        return response.json();
      })
      .then(setHealth)
      .catch(() => setError("Não foi possível consultar a API."));
  }, []);

  return (
    <main className="shell">
      <header>
        <div className="eyebrow">ORACLE CLOUD INFRASTRUCTURE</div>
        <h1>OCI ChaosLab</h1>
        <p>Chaos Engineering as a Service</p>
      </header>
      <section className="panel">
        <div className="panel-title">Control Plane</div>
        <div className="status-row">
          <span>Backend API</span>
          <strong className={health?.status === "ok" ? "ok" : "pending"}>
            {health?.status === "ok" ? "Online" : error || "Verificando..."}
          </strong>
        </div>
        <div className="status-row">
          <span>OCI Integration</span><strong className="pending">Em desenvolvimento</strong>
        </div>
        <div className="status-row">
          <span>Experiment Engine</span><strong className="pending">Desabilitado</strong>
        </div>
        <div className="status-row">
          <span>Execution Agent</span><strong className="pending">Não configurado</strong>
        </div>
      </section>
      <section className="notice">
        <strong>Ambiente de desenvolvimento</strong>
        <p>Esta versão é apenas a fundação da plataforma. Nenhuma ação de injeção de falhas está disponível.</p>
      </section>
      <footer>OCI ChaosLab · Foundation 0.1.0</footer>
    </main>
  );
}
