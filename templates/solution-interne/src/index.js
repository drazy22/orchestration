import { json, etatBase, etatSecrets } from "./lib.js";
import { identiteAccess } from "./acces_cloudflare.js";

const SECRETS = [];

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === "/health") {
      const base = await etatBase(env);
      const reglages = Boolean(env.ACCESS_EQUIPE && env.ACCESS_AUD);
      return json({
        ok: base === "ok" && (reglages || env.ENVIRONNEMENT === "dev"),
        approche: env.APPROCHE, mode_acces: env.MODE_ACCES, base,
        access_regle: reglages, environnement: env.ENVIRONNEMENT || "production",
        secrets: etatSecrets(env, SECRETS),
      });
    }
    const qui = await identiteAccess(request, env);
    if (!qui) return json({ erreur: "Accès réservé. Passe par la connexion Cloudflare Access." }, 403);

    if (url.pathname === "/api/moi") {
      const gerants = String(env.GERANT_EMAILS || "").toLowerCase().split(",").map((s) => s.trim()).filter(Boolean);
      return json({ email: qui.email, est_gerant: gerants.includes(qui.email), dev: Boolean(qui.dev) });
    }
    if (url.pathname === "/api/demandes" && request.method === "GET") {
      const { results } = await env.DB.prepare(
        "SELECT id, debut, fin, statut, cree_le FROM demandes WHERE proprietaire = ? ORDER BY cree_le DESC"
      ).bind(qui.email).all();
      return json({ demandes: results });
    }
    return env.ASSETS.fetch(request);
  },
};
