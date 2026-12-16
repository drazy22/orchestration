import { json, etatBase, etatSecrets } from "./lib.js";

const SECRETS = []; // ex. "RESEND_API_KEY" quand les comptes par lien magique seront construits

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === "/health") {
      const base = await etatBase(env);
      return json({ ok: base === "ok", approche: env.APPROCHE, mode_acces: env.MODE_ACCES, base, secrets: etatSecrets(env, SECRETS) });
    }
    return env.ASSETS.fetch(request);
  },
};
