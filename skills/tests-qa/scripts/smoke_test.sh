#!/usr/bin/env bash
# Test de fumée d'une app Worker. Usage : bash smoke_test.sh <url> [public|prive|code]
# Imprime une ligne par test : VU / ECHEC, et le code HTTP observé.
set -u
URL="${1:?usage : smoke_test.sh <url> [public|prive|code]}"
MODE="${2:-public}"
URL="${URL%/}"
VUS=0; ECHECS=0

code() { curl -s -o /dev/null -w '%{http_code}' --max-time 15 "$@"; }
ligne() { # statut test preuve
  printf '%-6s %-40s %s\n' "$1" "$2" "$3"
  if [ "$1" = "VU" ]; then VUS=$((VUS+1)); else ECHECS=$((ECHECS+1)); fi
}

SANTE=$(curl -s --max-time 15 "$URL/health" || true)
if echo "$SANTE" | grep -q '"ok": *true'; then ligne VU "/health ok" "$(echo "$SANTE" | head -c 200)"
else ligne ECHEC "/health ok" "réponse : $(echo "$SANTE" | head -c 200)"; fi

C=$(code "$URL/")
case "$MODE" in
  public)
    if [ "$C" = "200" ]; then ligne VU "page d'accueil publique" "HTTP $C"; else ligne ECHEC "page d'accueil publique" "HTTP $C"; fi ;;
  code)
    if [ "$C" = "302" ] || [ "$C" = "401" ]; then ligne VU "accueil refusé sans code" "HTTP $C"; else ligne ECHEC "accueil refusé sans code" "HTTP $C (attendu 302 ou 401)"; fi
    C2=$(code -X POST -d "code=mauvais-code-test" "$URL/acces")
    if [ "$C2" = "401" ] || [ "$C2" = "429" ]; then ligne VU "mauvais code refusé" "HTTP $C2"; else ligne ECHEC "mauvais code refusé" "HTTP $C2 (attendu 401)"; fi ;;
  prive)
    if [ "$C" = "302" ] || [ "$C" = "401" ] || [ "$C" = "403" ]; then ligne VU "accueil refusé sans identité" "HTTP $C"; else ligne ECHEC "accueil refusé sans identité" "HTTP $C (attendu 302/401/403)"; fi ;;
  *) echo "mode inconnu : $MODE"; exit 2 ;;
esac

C3=$(code "$URL/page-qui-n-existe-pas-$$")
if [ "$C3" != "500" ] && [ "$C3" != "000" ]; then ligne VU "pas d'erreur 500 sur page inconnue" "HTTP $C3"; else ligne ECHEC "pas d'erreur 500 sur page inconnue" "HTTP $C3"; fi

echo "Bilan : $VUS vus · $ECHECS échecs (les tests manuels restent à faire : mobile, deux comptes)"
[ "$ECHECS" -eq 0 ]
