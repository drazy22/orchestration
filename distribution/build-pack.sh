#!/usr/bin/env bash
# Construit le pack de skills :
#   dist/skills/<skill>.zip        un zip par skill (le dossier du skill en haut du zip, comme l'exige Claude)
#   dist/pack-complet.zip          le pack entier en UN plugin (Customize > Plugins > Upload plugin)
#   dist/starter/.claude/skills/   les skills prêts à copier dans un dépôt (Claude Code cloud)
# Option : --envoyer  envoie les zips dans le bucket R2 « pack-formation » (wrangler connecté requis)
set -euo pipefail
RACINE="$(cd "$(dirname "$0")/.." && pwd)"
SKILLS="$RACINE/skills"
DIST="$RACINE/dist"
VERSION="${VERSION:-1.0.0}"
rm -rf "$DIST" && mkdir -p "$DIST/skills" "$DIST/plugin/formation-orchestrateur/.claude-plugin" "$DIST/starter/.claude/skills"

LISTE=()
for d in "$SKILLS"/*/; do
  nom="$(basename "$d")"
  case "$nom" in existants|_*) continue ;; esac
  [ -f "$d/SKILL.md" ] || { echo "IGNORÉ $nom : pas de SKILL.md"; continue; }
  # Le nom du dossier doit être égal au champ name du SKILL.md
  champ="$(sed -n 's/^name: *//p' "$d/SKILL.md" | head -1)"
  [ "$champ" = "$nom" ] || { echo "ERREUR $nom : name='$champ' différent du dossier"; exit 1; }
  (cd "$SKILLS" && zip -qr -X "$DIST/skills/$nom.zip" "$nom" -x '*/__pycache__/*' '*.pyc' '*/.DS_Store')
  LISTE+=("$nom")
done
# Skills personnels déposés par le formateur dans skills/existants/<nom>/SKILL.md
for d in "$SKILLS"/existants/*/; do
  [ -f "$d/SKILL.md" ] || continue
  nom="$(basename "$d")"
  (cd "$SKILLS/existants" && zip -qr -X "$DIST/skills/$nom.zip" "$nom" -x '*/__pycache__/*' '*.pyc')
  LISTE+=("existants/$nom")
done

# Plugin : manifeste + skills/
P="$DIST/plugin/formation-orchestrateur"
mkdir -p "$P/skills"
for nom in "${LISTE[@]}"; do cp -r "$SKILLS/$nom" "$P/skills/"; cp -r "$SKILLS/$nom" "$DIST/starter/.claude/skills/"; done
find "$DIST" -name '__pycache__' -type d -prune -exec rm -rf {} +
cat > "$P/.claude-plugin/plugin.json" <<JSON
{
  "name": "formation-orchestrateur",
  "displayName": "Formation — De l'idée à l'app en ligne",
  "version": "$VERSION",
  "description": "Pack de skills de la formation : carnet de bord, choix de l'approche, douleur et preuves, verdict GO/NO GO calculé, build Cloudflare, accès, QA et déploiement, piloté par l'orchestrateur-produit.",
  "author": { "name": "Ghazi Mejaat — Growthist" },
  "license": "UNLICENSED"
}
JSON
cat > "$P/README.md" <<'MD'
# Formation — De l'idée à l'app en ligne

Pack de skills de la formation de Gazzy (Growthist). Il aide à passer d'une idée floue à une application en ligne, testée, avec un lien à partager. L'orchestrateur-produit enchaîne les autres skills et s'arrête aux points de contrôle où le participant décide. Les scores, coûts et contrôles d'accès sont calculés par des scripts. Aucune donnée n'est envoyée ailleurs que vers les services que le participant connecte lui-même (Cloudflare, GitHub, API Claude). Usage réservé aux participants de la formation.
MD
(cd "$DIST/plugin" && zip -qr -X "$DIST/pack-complet.zip" formation-orchestrateur)

echo "Skills : ${#LISTE[@]}"
ls -1 "$DIST/skills"
echo "Plugin : $DIST/pack-complet.zip ($(du -h "$DIST/pack-complet.zip" | cut -f1))"

if [ "${1:-}" = "--envoyer" ]; then
  for z in "$DIST"/skills/*.zip "$DIST/pack-complet.zip"; do
    npx wrangler r2 object put "pack-formation/pack/$(basename "$z")" --file "$z" --content-type application/zip --remote
  done
fi
