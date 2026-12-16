// Accès privé par email : Cloudflare Access protège le nom d'hôte, et le Worker vérifie
// en plus la signature du jeton (en-tête Cf-Access-Jwt-Assertion). Sans jeton valide : 403.
// Réglages (variables, pas secrets) : ACCESS_EQUIPE (ex. "monequipe") et ACCESS_AUD (AUD tag de l'application).

let cacheCles = { jusqua: 0, cles: [] };

function b64urlVersOctets(s) {
  s = s.replace(/-/g, "+").replace(/_/g, "/");
  while (s.length % 4) s += "=";
  return Uint8Array.from(atob(s), (c) => c.charCodeAt(0));
}

function b64urlVersJson(s) {
  return JSON.parse(new TextDecoder().decode(b64urlVersOctets(s)));
}

async function clesPubliques(equipe) {
  if (Date.now() < cacheCles.jusqua && cacheCles.cles.length) return cacheCles.cles;
  const rep = await fetch(`https://${equipe}.cloudflareaccess.com/cdn-cgi/access/certs`);
  if (!rep.ok) throw new Error(`certs Access : HTTP ${rep.status}`);
  const { keys } = await rep.json();
  cacheCles = { jusqua: Date.now() + 3600 * 1000, cles: keys || [] };
  return cacheCles.cles;
}

export async function identiteAccess(request, env) {
  // Raccourci réservé au développement local : ENVIRONNEMENT=dev ET ACCESS_DEV_EMAIL dans .dev.vars.
  if (env.ENVIRONNEMENT === "dev" && env.ACCESS_DEV_EMAIL) return { email: env.ACCESS_DEV_EMAIL, dev: true };

  const jeton = request.headers.get("cf-access-jwt-assertion");
  if (!jeton || !env.ACCESS_EQUIPE || !env.ACCESS_AUD) return null;
  const morceaux = jeton.split(".");
  if (morceaux.length !== 3) return null;
  try {
    const entete = b64urlVersJson(morceaux[0]);
    const charge = b64urlVersJson(morceaux[1]);
    const cle = (await clesPubliques(env.ACCESS_EQUIPE)).find((k) => k.kid === entete.kid);
    if (!cle || entete.alg !== "RS256") return null;
    const cleCrypto = await crypto.subtle.importKey("jwk", cle, { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" }, false, ["verify"]);
    const valide = await crypto.subtle.verify(
      "RSASSA-PKCS1-v1_5", cleCrypto, b64urlVersOctets(morceaux[2]),
      new TextEncoder().encode(`${morceaux[0]}.${morceaux[1]}`));
    if (!valide) return null;
    const aud = Array.isArray(charge.aud) ? charge.aud : [charge.aud];
    if (!aud.includes(env.ACCESS_AUD)) return null;
    if (charge.iss !== `https://${env.ACCESS_EQUIPE}.cloudflareaccess.com`) return null;
    if (!charge.exp || charge.exp < Date.now() / 1000) return null;
    return { email: String(charge.email || "").toLowerCase() };
  } catch {
    return null;
  }
}
