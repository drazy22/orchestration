import { json, etatBase, etatSecrets } from "./lib.js";
import { sessionValide, traiterCode, pageCode } from "./acces_code.js";

const SECRETS = ["CODE_ACCES_HASH", "COOKIE_SECRET", "ANTHROPIC_API_KEY"];
const QUOTA_DEFAUT = 20;

async function quotaRestant(env, id) {
  const jour = new Date().toISOString().slice(0, 10);
  const cle = `quota:${jour}:${id}`;
  const max = Number(env.QUOTA_IA_JOUR || QUOTA_DEFAUT);
  const utilise = Number((await env.KV.get(cle)) || 0);
  return { cle, max, utilise, restant: Math.max(0, max - utilise) };
}

const CONSIGNE = "Tu rédiges une réponse courte, polie et personnelle à un avis client de restaurant, en français. Pas de promesse de remboursement. Pas d'invention de faits. 80 mots maximum.";

// Claude (clé API) si elle est remplie ; sinon Workers AI (binding AI), utile pour une démo sans compte API.
async function brouillonIA(env, avis) {
  if (!env.ANTHROPIC_API_KEY && env.AI) {
    const r = await env.AI.run(env.MODELE_SECOURS || "@cf/meta/llama-3.3-70b-instruct-fp8-fast", {
      messages: [{ role: "system", content: CONSIGNE }, { role: "user", content: `Avis client :\n${avis}` }],
      max_tokens: 300,
    });
    // Selon le modèle : { response } (format Workers AI) ou { choices } (format OpenAI).
    const texte = r?.response ?? r?.choices?.[0]?.message?.content ?? "";
    return String(texte).trim();
  }
  const rep = await fetch("https://api.anthropic.com/v1/messages", {
    method: "POST",
    headers: { "x-api-key": env.ANTHROPIC_API_KEY, "anthropic-version": "2023-06-01", "content-type": "application/json" },
    body: JSON.stringify({
      model: env.MODELE_IA,
      max_tokens: 400,
      system: CONSIGNE,
      messages: [{ role: "user", content: `Avis client :\n${avis}` }],
    }),
  });
  if (!rep.ok) throw new Error(`API IA : HTTP ${rep.status}`);
  const d = await rep.json();
  return (d.content || []).filter((b) => b.type === "text").map((b) => b.text).join("\n").trim();
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === "/health") {
      const base = await etatBase(env);
      const secrets = etatSecrets(env, SECRETS);
      const accesOk = secrets.CODE_ACCES_HASH === "rempli" && secrets.COOKIE_SECRET === "rempli";
      return json({ ok: base === "ok" && accesOk && Boolean(env.KV), approche: env.APPROCHE, mode_acces: env.MODE_ACCES,
        base, kv: env.KV ? "ok" : "absent", ia: secrets.ANTHROPIC_API_KEY === "rempli" ? "claude" : (env.AI ? "workers-ai (secours)" : "clé vide"), secrets });
    }
    if (url.pathname === "/acces") {
      return request.method === "POST" ? traiterCode(request, env) : pageCode();
    }
    const session = await sessionValide(request, env);
    if (!session) {
      if (url.pathname.startsWith("/api/")) return json({ erreur: "code d'accès requis" }, 401);
      return Response.redirect(new URL("/acces", url).toString(), 302);
    }

    if (url.pathname === "/api/brouillon" && request.method === "POST") {
      const { avis } = await request.json().catch(() => ({}));
      if (!avis || String(avis).length > 3000) return json({ erreur: "avis manquant ou trop long" }, 400);
      if (!env.ANTHROPIC_API_KEY && !env.AI) return json({ erreur: "clé IA vide : npx wrangler secret put ANTHROPIC_API_KEY" }, 503);
      const q = await quotaRestant(env, session.id);
      if (q.restant <= 0) return json({ erreur: `quota du jour atteint (${q.max})` }, 429);
      await env.KV.put(q.cle, String(q.utilise + 1), { expirationTtl: 2 * 24 * 3600 });
      let reponse;
      try {
        reponse = await brouillonIA(env, String(avis));
      } catch (e) {
        return json({ erreur: String(e.message) }, 502);
      }
      const ligne = await env.DB.prepare(
        "INSERT INTO brouillons (proprietaire, avis, reponse) VALUES (?, ?, ?) RETURNING id, statut"
      ).bind(session.id, String(avis), reponse).first();
      return json({ ...ligne, reponse, quota_restant: q.restant - 1 });
    }
    if (url.pathname === "/api/brouillons" && request.method === "GET") {
      const { results } = await env.DB.prepare(
        "SELECT id, avis, reponse, statut, cree_le FROM brouillons WHERE proprietaire = ? ORDER BY id DESC LIMIT 50"
      ).bind(session.id).all();
      return json({ brouillons: results });
    }
    const valider = url.pathname.match(/^\/api\/brouillons\/(\d+)\/valider$/);
    if (valider && request.method === "POST") {
      // L'humain valide. L'agent ne publie jamais seul.
      const r = await env.DB.prepare(
        "UPDATE brouillons SET statut = 'valide', valide_le = datetime('now') WHERE id = ? AND proprietaire = ?"
      ).bind(Number(valider[1]), session.id).run();
      return r.meta.changes ? json({ id: Number(valider[1]), statut: "valide" }) : json({ erreur: "introuvable" }, 404);
    }
    return env.ASSETS.fetch(request);
  },
};
