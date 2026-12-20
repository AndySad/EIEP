import { useEffect, useState } from "react";
import { checkApi } from "../services/api";

type ConnectionState = "checking" | "connected" | "unavailable";

export default function App() {
  const [connection, setConnection] = useState<ConnectionState>("checking");

  useEffect(() => {
    let active = true;
    checkApi().then((available) => {
      if (active) setConnection(available ? "connected" : "unavailable");
    });
    return () => {
      active = false;
    };
  }, []);

  const labels: Record<ConnectionState, string> = {
    checking: "Sprawdzanie połączenia…",
    connected: "Backend jest dostępny",
    unavailable: "Backend jest niedostępny",
  };

  return (
    <main className="shell">
      <section className="card" aria-labelledby="page-title">
        <p className="eyebrow">Szkielet aplikacji lokalnej</p>
        <h1 id="page-title">EIEP</h1>
        <p className="description">
          Ewidencja Instalacji Elektrycznych i Protokoły Pomiarowe
        </p>
        <p className={`connection connection--${connection}`} role="status">
          <span className="connection__dot" aria-hidden="true" />
          {labels[connection]}
        </p>
      </section>
    </main>
  );
}
