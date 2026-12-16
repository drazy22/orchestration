// Point d'entrée de secours : même app, mais la page est embarquée dans le Worker
// au lieu d'être servie par Workers Assets. Sert quand l'envoi des assets est
// bloqué (ex. déploiement depuis un environnement cloud avec proxy qui réécrit
// l'en-tête Authorization). Config : wrangler.sans-assets.jsonc.
import app from "./index.js";
import page from "../public/index.html";

const ASSETS = {
  async fetch(request) {
    const { pathname } = new URL(request.url);
    if (pathname === "/" || pathname === "/index.html") {
      return new Response(page, { headers: { "content-type": "text/html; charset=utf-8" } });
    }
    return new Response("Introuvable", { status: 404 });
  },
};

export default {
  fetch(request, env, ctx) {
    return app.fetch(request, { ...env, ASSETS }, ctx);
  },
};
