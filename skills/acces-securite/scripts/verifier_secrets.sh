#!/usr/bin/env bash
# Vérifie les secrets d'un projet Worker sans jamais afficher leurs valeurs.
# Usage : bash verifier_secrets.sh [dossier_du_projet]
set -u
DOSSIER="${1:-.}"
cd "$DOSSIER" || { echo "Dossier introuvable : $DOSSIER"; exit 2; }
ALERTE=0

echo "== 1. Fichiers sensibles ignorés par Git"
if [ -f .gitignore ] && grep -qxE '\.dev\.vars|\.dev\.vars\*|\.env|\.env\*' .gitignore; then
  echo "OK    .dev.vars / .env ignorés"
else
  echo "ALERTE .gitignore ne contient pas .dev.vars"; ALERTE=1
fi
if [ -d .git ] && git ls-files --error-unmatch .dev.vars >/dev/null 2>&1; then
  echo "ALERTE .dev.vars est suivi par Git : le retirer (git rm --cached .dev.vars) et changer les clés"; ALERTE=1
fi

echo "== 2. Clés écrites en dur dans le code"
MOTIFS='sk-ant-[A-Za-z0-9_-]{10,}|sk_live_[A-Za-z0-9]{10,}|re_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----'
TROUVES=$(grep -rIlE "$MOTIFS" --exclude-dir=node_modules --exclude-dir=.git --exclude-dir=.wrangler --exclude=.dev.vars . 2>/dev/null || true)
if [ -n "$TROUVES" ]; then
  echo "ALERTE clé probable dans : $TROUVES (valeur non affichée)"; ALERTE=1
else
  echo "OK    aucune clé reconnue dans le code"
fi

echo "== 3. Secrets attendus (d'après .dev.vars.example)"
if [ ! -f .dev.vars.example ]; then
  echo "INFO  pas de .dev.vars.example"
else
  ATTENDUS=$(grep -oE '^[A-Z][A-Z0-9_]*' .dev.vars.example | sort -u)
  EN_LIGNE=""
  if command -v npx >/dev/null 2>&1; then
    EN_LIGNE=$(npx --no-install wrangler secret list 2>/dev/null | grep -oE '"name": *"[A-Z0-9_]+"' | grep -oE '[A-Z0-9_]+"$' | tr -d '"' || true)
  fi
  for nom in $ATTENDUS; do
    local_etat="vide"
    if [ -f .dev.vars ] && grep -qE "^${nom}=.+" .dev.vars; then local_etat="rempli"; fi
    if [ -z "$EN_LIGNE" ]; then ligne_etat="inconnu (wrangler non connecté)"
    elif echo "$EN_LIGNE" | grep -qx "$nom"; then ligne_etat="rempli"
    else ligne_etat="vide"; fi
    printf '%-24s local : %-7s en ligne : %s\n' "$nom" "$local_etat" "$ligne_etat"
  done
fi

echo "== Bilan"
if [ "$ALERTE" -eq 0 ]; then echo "AUCUNE ALERTE"; else echo "ALERTES À CORRIGER"; fi
exit "$ALERTE"
