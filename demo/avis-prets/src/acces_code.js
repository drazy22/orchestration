// Accès par code : empreinte du code en secret, cookie signé avec expiration, limite de tentatives par IP.
import { html, hmacHex, sha256hex, egalConstant, lireCookie, echapper } from "./lib.js";

const NOM_COOKIE = "acces";
const DUREE_COOKIE_S = 7 * 24 * 3600;
const TENTATIVES_MAX = 5;
const FENETRE_S = 15 * 60;

export async function sessionValide(request, env) {
  const valeur = lireCookie(request, NOM_COOKIE);
  if (!valeur || !env.COOKIE_SECRET) return null;
  const [id, exp, sig] = valeur.split(".");
  if (!id || !exp || !sig) return null;
  if (Number(exp) < Date.now() / 1000) return null;
  const attendu = await hmacHex(env.COOKIE_SECRET, `${id}.${exp}`);
  return egalConstant(sig, attendu) ? { id } : null;
}

async function tropDeTentatives(env, ip) {
  if (!env.KV) return false;
  const cle = `tentatives:${ip}`;
  const n = Number((await env.KV.get(cle)) || 0);
  return n >= TENTATIVES_MAX;
}

async function noterTentative(env, ip) {
  if (!env.KV) return;
  const cle = `tentatives:${ip}`;
  const n = Number((await env.KV.get(cle)) || 0) + 1;
  await env.KV.put(cle, String(n), { expirationTtl: FENETRE_S });
}

export function pageCode(message = "", statut = 200) {
  return html(`<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Accès bêta</title><style>body{font-family:system-ui,sans-serif;max-width:28rem;margin:4rem auto;padding:0 1rem}input,button{font-size:1rem;padding:.6rem;width:100%;box-sizing:border-box;margin-top:.5rem}.err{color:#b00020}</style></head>
<body><h1>Accès bêta</h1><p>Entre le code qu'on t'a donné.</p>
${message ? `<p class="err">${echapper(message)}</p>` : ""}
<form method="post" action="/acces"><label for="code">Code d'accès</label><input id="code" name="code" type="password" autocomplete="off" required><button type="submit">Entrer</button></form></body></html>`, statut);
}

export async function traiterCode(request, env) {
  const ip = request.headers.get("cf-connecting-ip") || "local";
  if (await tropDeTentatives(env, ip)) return pageCode("Trop d'essais. Réessaie dans 15 minutes.", 429);
  if (!env.CODE_ACCES_HASH || !env.COOKIE_SECRET) return pageCode("Accès pas encore configuré (secrets vides).", 503);
  const form = await request.formData();
  const code = String(form.get("code") || "");
  const ok = egalConstant(await sha256hex(code), String(env.CODE_ACCES_HASH).trim().toLowerCase());
  if (!ok) {
    await noterTentative(env, ip);
    return pageCode("Code incorrect.", 401);
  }
  const id = crypto.randomUUID();
  const exp = Math.floor(Date.now() / 1000) + DUREE_COOKIE_S;
  const sig = await hmacHex(env.COOKIE_SECRET, `${id}.${exp}`);
  return new Response(null, {
    status: 303,
    headers: {
      location: "/",
      "set-cookie": `${NOM_COOKIE}=${id}.${exp}.${sig}; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=${DUREE_COOKIE_S}`,
    },
  });
}
