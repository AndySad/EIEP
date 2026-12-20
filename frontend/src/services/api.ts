interface HealthResponse {
  status: "ok";
}

export async function checkApi(): Promise<boolean> {
  try {
    const response = await fetch("/api/health", { headers: { Accept: "application/json" } });
    if (!response.ok) return false;
    const payload = (await response.json()) as HealthResponse;
    return payload.status === "ok";
  } catch {
    return false;
  }
}
