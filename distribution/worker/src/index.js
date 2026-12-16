// Page de téléchargement du pack : email + code de la formation + consentement + Turnstile.
// Le code est comparé à une empreinte (secret CODE_FORMATION_HASH). Les zips sont dans R2.
// Les liens de téléchargement sont signés et expirent au bout de 24 h.
import { json, html, echapper, sha256hex, hmacHex, egalConstant, etatBase, etatSecrets } from "./lib.js";

const SECRETS = ["CODE_FORMATION_HASH", "LIEN_SECRET", "TURNSTILE_SECRET", "RESEND_API_KEY"];
const TENTATIVES_MAX = 5;
const FENETRE_S = 15 * 60;
const DUREE_LIEN_S = 24 * 3600;
const PREFIXE = "pack/";
const TEXTE_CONSENTEMENT =
  "J'accepte que mon email soit conservé 12 mois par le formateur pour m'envoyer le pack et les mises à jour de la formation. Je peux demander sa suppression à tout moment.";

function page(titre, corps, statut = 200, env = {}) {
  return html(`<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>${echapper(titre)}</title>
<script src="https://challenges.cloudflare.com/turnstile/v0/api.js" async defer></script>
<style>body{font-family:system-ui,sans-serif;max-width:36rem;margin:3rem auto;padding:0 1rem;line-height:1.5;color:#1a1a1a}
input[type=email],input[type=password]{font-size:1rem;padding:.6rem;width:100%;box-sizing:border-box;margin:.3rem 0 1rem}
button{font-size:1rem;padding:.7rem 1.2rem;background:#1b5e20;color:#fff;border:0;border-radius:.3rem}
.err{color:#b00020}.petit{font-size:.85rem;color:#555}li{margin:.3rem 0}</style></head>
<body>${corps}<p class="petit"><a href="/mentions">Mentions et données personnelles</a></p></body></html>`, statut);
}

function formulaire(env, message = "", statut = 200) {
  return page("Pack de la formation", `<h1>Télécharger le pack</h1>
<p>Entre ton email et le code donné pendant la formation.</p>
${message ? `<p class="err">${echapper(message)}</p>` : ""}
<form method="post" action="/inscription">
<label for="email">Email</label><input id="email" name="email" type="email" required autocomplete="email">
<label for="code">Code de la formation</label><input id="code" name="code" type="password" required autocomplete="off">
<p><label><input type="checkbox" name="consentement" value="oui" required> ${echapper(TEXTE_CONSENTEMENT)}</label></p>
<div class="cf-turnstile" data-sitekey="${echapper(env.TURNSTILE_SITEKEY || "")}"></div>
<p><button type="submit">Recevoir le pack</button></p></form>`, statut, env);
}

async function turnstileOk(env, jeton, ip) {
  if (env.ENVIRONNEMENT === "dev" && env.TURNSTILE_DESACTIVE_EN_DEV === "oui") return true;
  if (!env.TURNSTILE_SECRET || !jeton) return false;
  const corps = new FormData();
  corps.append("secret", env.TURNSTILE_SECRET);
  corps.append("response", jeton);
  if (ip) corps.append("remoteip", ip);
  const rep = await fetch("https://challenges.cloudflare.com/turnstile/v0/siteverify", { method: "POST", body: corps });
  const d = await rep.json().catch(() => ({}));
  return d.success === true;
}

async function compterTentative(env, ip) {
  const cle = `tentatives:${ip}`;
  const n = Number((await env.KV.get(cle)) || 0) + 1;
  await env.KV.put(cle, String(n), { expirationTtl: FENETRE_S });
  return n;
}

async function lienSigne(env, fichier, email) {
  const exp = Math.floor(Date.now() / 1000) + DUREE_LIEN_S;
  const charge = `${fichier}|${email}|${exp}`;
  const sig = await hmacHex(env.LIEN_SECRET, charge);
  return `/telecharger?f=${encodeURIComponent(fichier)}&e=${encodeURIComponent(email)}&x=${exp}&s=${sig}`;
}

async function listeFichiers(env) {
  const liste = await env.PACK.list({ prefix: PREFIXE });
  return liste.objects.map((o) => o.key.slice(PREFIXE.length)).filter((n) => n.endsWith(".zip")).sort((a, b) =>
    a === "pack-complet.zip" ? -1 : b === "pack-complet.zip" ? 1 : a.localeCompare(b));
}

async function envoyerEmail(env, email, liens, origine) {
  if (!env.RESEND_API_KEY || !env.EMAIL_EXPEDITEUR) return "non envoyé (envoi d'email non configuré)";
  const lignes = liens.map((l) => `${l.nom} : ${origine}${l.url}`).join("\n");
  const rep = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: { authorization: `Bearer ${env.RESEND_API_KEY}`, "content-type": "application/json" },
    body: JSON.stringify({
      from: env.EMAIL_EXPEDITEUR, to: [email], subject: "Ton pack de la formation",
      text: `Bonjour,\n\nVoici tes liens (valables 24 h) :\n${lignes}\n\nGuide d'installation : participants/00-avant-la-session.md\n`,
    }),
  });
  return rep.ok ? "envoyé" : `échec de l'envoi (HTTP ${rep.status})`;
}

async function inscription(request, env, url) {
  const ip = request.headers.get("cf-connecting-ip") || "local";
  const n = Number((await env.KV.get(`tentatives:${ip}`)) || 0);
  if (n >= TENTATIVES_MAX) return formulaire(env, "Trop d'essais. Réessaie dans 15 minutes.", 429);
  if (!env.CODE_FORMATION_HASH || !env.LIEN_SECRET) return formulaire(env, "Page pas encore configurée.", 503);

  const form = await request.formData();
  const email = String(form.get("email") || "").trim().toLowerCase();
  const code = String(form.get("code") || "");
  const consentement = form.get("consentement") === "oui";
  if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email) || email.length > 200) return formulaire(env, "Email invalide.", 400);
  if (!consentement) return formulaire(env, "La case de consentement est obligatoire.", 400);
  if (!(await turnstileOk(env, form.get("cf-turnstile-response"), ip))) return formulaire(env, "Vérification anti-robot échouée. Recharge la page.", 403);

  const ok = egalConstant(await sha256hex(code.trim()), String(env.CODE_FORMATION_HASH).trim().toLowerCase());
  if (!ok) {
    await compterTentative(env, ip);
    return formulaire(env, "Code incorrect.", 401);
  }

  await env.DB.prepare(
    `INSERT INTO inscrits (email, consentement_texte, formation) VALUES (?, ?, ?)
     ON CONFLICT(email, formation) DO UPDATE SET derniere_visite = datetime('now')`
  ).bind(email, TEXTE_CONSENTEMENT, env.FORMATION || "module-4").run();

  const fichiers = await listeFichiers(env);
  const liens = [];
  for (const nom of fichiers) liens.push({ nom, url: await lienSigne(env, nom, email) });
  const statutEmail = await envoyerEmail(env, email, liens, url.origin);
  const items = liens.map((l) => `<li><a href="${echapper(l.url)}">${echapper(l.nom)}</a></li>`).join("");
  return page("Ton pack", `<h1>C'est bon</h1>
<p>${liens.length ? `<a href="${echapper(liens[0].url)}"><button>Tout télécharger</button></a>` : "Aucun fichier en ligne pour l'instant."}</p>
<ul>${items}</ul>
<p class="petit">Liens valables 24 h. Email : ${echapper(statutEmail)}.<br>Installation : suis le guide « Avant la session ».</p>`, 200, env);
}

async function telecharger(env, url) {
  const f = url.searchParams.get("f") || "";
  const e = url.searchParams.get("e") || "";
  const x = Number(url.searchParams.get("x") || 0);
  const s = url.searchParams.get("s") || "";
  if (!f.endsWith(".zip") || f.includes("/") || !env.LIEN_SECRET) return json({ erreur: "lien invalide" }, 400);
  if (x < Date.now() / 1000) return json({ erreur: "lien expiré : refais la demande sur la page d'accueil" }, 410);
  const attendu = await hmacHex(env.LIEN_SECRET, `${f}|${e}|${x}`);
  if (!egalConstant(s, attendu)) return json({ erreur: "lien invalide" }, 403);
  const objet = await env.PACK.get(PREFIXE + f);
  if (!objet) return json({ erreur: "fichier introuvable" }, 404);
  await env.DB.prepare("UPDATE inscrits SET telechargements = telechargements + 1 WHERE email = ? AND formation = ?")
    .bind(e, env.FORMATION || "module-4").run();
  return new Response(objet.body, {
    headers: { "content-type": "application/zip", "content-disposition": `attachment; filename="${f}"` },
  });
}

function mentions(env) {
  const contact = echapper(env.EMAIL_FORMATEUR || "EMAIL_FORMATEUR à renseigner");
  return page("Mentions", `<h1>Mentions et données personnelles</h1>
<p><strong>Qui collecte :</strong> ${echapper(env.RESPONSABLE || "le formateur")}, contact : ${contact}.</p>
<p><strong>Quoi :</strong> ton email, la date, le texte exact de la case cochée, le nombre de téléchargements.</p>
<p><strong>Pourquoi :</strong> t'envoyer le pack de la formation et ses mises à jour (base légale : ton consentement).</p>
<p><strong>Combien de temps :</strong> 12 mois après ta dernière visite, puis suppression.</p>
<p><strong>Tes droits :</strong> accès, correction, suppression, retrait du consentement : écris à ${contact}. Tu peux aussi saisir la CNIL.</p>
<p><strong>Hébergement :</strong> Cloudflare (données stockées dans D1, fichiers dans R2).</p>
<p><a href="/">Retour</a></p>`, 200, env);
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === "/health") {
      const base = await etatBase(env);
      return json({ ok: base === "ok" && Boolean(env.KV && env.PACK) && Boolean(env.CODE_FORMATION_HASH && env.LIEN_SECRET),
        base, kv: env.KV ? "ok" : "absent", r2: env.PACK ? "ok" : "absent",
        turnstile: env.TURNSTILE_SITEKEY ? "réglé" : "non réglé",
        environnement: env.ENVIRONNEMENT || "production", secrets: etatSecrets(env, SECRETS) });
    }
    if (url.pathname === "/" && request.method === "GET") return formulaire(env);
    if (url.pathname === "/inscription" && request.method === "POST") return inscription(request, env, url);
    if (url.pathname === "/telecharger") return telecharger(env, url);
    if (url.pathname === "/mentions") return mentions(env);
    return json({ erreur: "page introuvable" }, 404);
  },
};
