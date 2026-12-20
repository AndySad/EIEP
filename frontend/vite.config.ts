import { defineConfig, loadEnv } from "vite";
import react from "@vitejs/plugin-react";

function localPathFromFileUrl(url: URL): string {
  const pathname = decodeURIComponent(url.pathname);
  return pathname.replace(/^\/([A-Za-z]:\/)/, "$1");
}

const repositoryRoot = localPathFromFileUrl(new URL("../", import.meta.url));

export default defineConfig(({ mode }) => {
  const env = loadEnv(mode, repositoryRoot, "EIEP_");
  const backendHost = env.EIEP_BACKEND_HOST;
  const backendPort = Number(env.EIEP_BACKEND_PORT);
  if (!backendHost || !Number.isInteger(backendPort) || backendPort < 1 || backendPort > 65535) {
    throw new Error("Wymagane są poprawne ustawienia EIEP_BACKEND_HOST i EIEP_BACKEND_PORT w .env.");
  }

  return {
    envDir: repositoryRoot,
    plugins: [react()],
    server: {
      strictPort: true,
      proxy: {
        "/api": {
          target: "http://" + backendHost + ":" + backendPort,
          changeOrigin: true,
        },
      },
    },
  };
});
