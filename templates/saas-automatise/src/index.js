import { json, etatBase, etatSecrets } from "./lib.js";

const SECRETS = []; // ex. "RESEND_API_KEY" pour les rappels par email

async function dernierPassage(env) {
  try {
    return await env.DB.prepare("SELECT tache, passe_le, resultat FROM taches_planifiees ORDER BY id DESC LIMIT 1").first();
  } catch {
    return null;
  }
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === "/health") {
      const base = await etatBase(env);
      return json({ ok: base === "ok", approche: env.APPROCHE, mode_acces: env.MODE_ACCES, base,
        dernier_passage_planifie: await dernierPassage(env), secrets: etatSecrets(env, SECRETS) });
    }
    return env.ASSETS.fetch(request);
  },

  // Tâche planifiée (voir "triggers.crons" dans wrangler.jsonc). En local :
  //   npx wrangler dev --test-scheduled   puis   curl "localhost:8787/__scheduled?cron=0+7+*+*+*"
  async scheduled(controller, env, ctx) {
    // V1 : ici, chercher les rendez-vous de demain et envoyer les rappels.
    const resultat = "aucun rappel à envoyer (squelette)";
    await env.DB.prepare("INSERT INTO taches_planifiees (tache, resultat) VALUES (?, ?)")
      .bind(controller.cron || "manuel", resultat).run();
  },
};
