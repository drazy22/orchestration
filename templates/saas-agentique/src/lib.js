// Outils communs. Aucun secret ici : les valeurs viennent de env (wrangler secret / .dev.vars).

export function json(donnees, statut = 200, entetes = {}) {
  return new Response(JSON.stringify(donnees, null, 2), {
    status: statut,
    headers: { "content-type": "application/json; charset=utf-8", ...entetes },
  });
}

export function html(corps, statut = 200, entetes = {}) {
  return new Response(corps, {
    status: statut,
    headers: { "content-type": "text/html; charset=utf-8", ...entetes },
  });
}

export function echapper(texte) {
  return String(texte).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
}

const enc = new TextEncoder();

export async function sha256hex(texte) {
  const h = await crypto.subtle.digest("SHA-256", enc.encode(texte));
  return [...new Uint8Array(h)].map((b) => b.toString(16).padStart(2, "0")).join("");
}

export async function hmacHex(secret, texte) {
  const cle = await crypto.subtle.importKey("raw", enc.encode(secret), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const sig = await crypto.subtle.sign("HMAC", cle, enc.encode(texte));
  return [...new Uint8Array(sig)].map((b) => b.toString(16).padStart(2, "0")).join("");
}

// Comparaison à temps constant (pour des chaînes de même format, ex. empreintes hex).
export function egalConstant(a, b) {
  a = String(a); b = String(b);
  let diff = a.length ^ b.length;
  const n = Math.max(a.length, b.length);
  for (let i = 0; i < n; i++) diff |= (a.charCodeAt(i) || 0) ^ (b.charCodeAt(i) || 0);
  return diff === 0;
}

export function lireCookie(request, nom) {
  const brut = request.headers.get("cookie") || "";
  for (const morceau of brut.split(";")) {
    const [k, ...v] = morceau.trim().split("=");
    if (k === nom) return v.join("=");
  }
  return null;
}

export async function etatBase(env) {
  if (!env.DB) return "absente";
  try {
    await env.DB.prepare("SELECT 1").first();
    return "ok";
  } catch {
    return "erreur";
  }
}

// Ne renvoie jamais une valeur : seulement « rempli » ou « vide ».
export function etatSecrets(env, noms) {
  return Object.fromEntries(noms.map((n) => [n, env[n] ? "rempli" : "vide"]));
}
