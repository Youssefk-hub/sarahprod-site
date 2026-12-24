import path from "path";
import react from "@vitejs/plugin-react";
import { defineConfig } from "vite";

// le site est servi depuis la racine de sarahprod.com ; le code et les images de l'appli vivent dans /n/
export default defineConfig({
  base: "/n/",
  plugins: [react()],
  build: { outDir: "../n", emptyOutDir: false, assetsDir: "assets" },
  resolve: { alias: { "@": path.resolve(__dirname, "./src") } },
});
