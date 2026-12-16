#!/usr/bin/env python3
"""Lit et écrit l'état d'un projet (etat.json) pour que l'orchestrateur puisse reprendre.

Usage :
    python3 etat.py init                       # crée etat.json à l'étape 0
    python3 etat.py voir                       # affiche l'état
    python3 etat.py valider 3 verdict=GO score=77
                                               # marque l'étape 3 validée, avec des infos
    python3 etat.py echec 8 "test mobile KO"   # note un échec (compte les tentatives)
    python3 etat.py reprendre                  # dit quelle étape lancer maintenant
Option : --fichier chemin/etat.json (par défaut ./etat.json)
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import pathlib
import sys

ETAPES = {
    0: "Lire le carnet (questions si sections 1-4 vides)",
    1: "choix-approche — POINT DE CONTRÔLE : approche confirmée",
    2: "carte-douleur + chasse-preuves",
    3: "avocat-du-diable + verdict-go-nogo — POINT DE CONTRÔLE : verdict",
    4: "copie-app (approche A seulement)",
    5: "dossier-de-build — POINT DE CONTRÔLE : V1 et mode d'accès",
    6: "base-de-donnees + build-cloudflare",
    7: "acces-securite (+ revue ECC si installé)",
    8: "tests-qa (3 tentatives max)",
    9: "deploiement-lien — POINT DE CONTRÔLE avant accès public",
    10: "RAPPORT.md + carnet (sections 9 à 12)",
}
POINTS_DE_CONTROLE = {1, 3, 5, 9}
TENTATIVES_MAX = 3


def maintenant() -> str:
    return dt.datetime.now().isoformat(timespec="seconds")


def charger(chemin: pathlib.Path) -> dict:
    if not chemin.exists():
        raise SystemExit(f"Pas de {chemin}. Lance d'abord : etat.py init")
    return json.loads(chemin.read_text(encoding="utf-8"))


def sauver(chemin: pathlib.Path, etat: dict) -> None:
    etat["mis_a_jour"] = maintenant()
    chemin.write_text(json.dumps(etat, ensure_ascii=False, indent=2), encoding="utf-8")


def etape_suivante(etat: dict) -> int | None:
    validees = set(etat.get("validees", []))
    approche = etat.get("infos", {}).get("approche")
    verdict = etat.get("infos", {}).get("verdict")
    for n in sorted(ETAPES):
        if n in validees:
            continue
        if n == 4 and approche and approche != "A":
            continue
        if n > 3 and verdict == "STOP":
            return None
        return n
    return None


def main(argv=None) -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--fichier", default="etat.json")
    sous = p.add_subparsers(dest="cmd", required=True)
    sous.add_parser("init")
    sous.add_parser("voir")
    sous.add_parser("reprendre")
    v = sous.add_parser("valider")
    v.add_argument("etape", type=int)
    v.add_argument("infos", nargs="*", help="cle=valeur")
    e = sous.add_parser("echec")
    e.add_argument("etape", type=int)
    e.add_argument("raison")
    a = p.parse_args(argv)
    chemin = pathlib.Path(a.fichier)

    if a.cmd == "init":
        if chemin.exists():
            print(f"{chemin} existe déjà : rien changé. Utilise « reprendre ».")
            return 0
        sauver(chemin, {"cree_le": maintenant(), "validees": [], "echecs": {}, "infos": {}})
        print(f"{chemin} créé. Étape à lancer : 0 — {ETAPES[0]}")
        return 0

    etat = charger(chemin)
    if a.cmd == "voir":
        print(json.dumps(etat, ensure_ascii=False, indent=2))
    elif a.cmd == "valider":
        if a.etape not in ETAPES:
            print(f"Étape inconnue : {a.etape}", file=sys.stderr)
            return 2
        for kv in a.infos:
            if "=" not in kv:
                print(f"Format attendu cle=valeur : {kv}", file=sys.stderr)
                return 2
            k, val = kv.split("=", 1)
            etat["infos"][k] = val
        if a.etape not in etat["validees"]:
            etat["validees"].append(a.etape)
        sauver(chemin, etat)
        print(f"Étape {a.etape} validée.")
    elif a.cmd == "echec":
        cle = str(a.etape)
        liste = etat["echecs"].setdefault(cle, [])
        liste.append({"quand": maintenant(), "raison": a.raison})
        sauver(chemin, etat)
        if len(liste) >= TENTATIVES_MAX:
            print(f"ARRÊT : {len(liste)} échecs sur l'étape {a.etape}. Explique au participant et attends.")
            return 3
        print(f"Échec {len(liste)}/{TENTATIVES_MAX} noté sur l'étape {a.etape}.")
        return 0
    if a.cmd in ("reprendre", "valider"):
        n = etape_suivante(etat)
        if n is None:
            fin = "verdict STOP : on ne construit pas." if etat["infos"].get("verdict") == "STOP" \
                else "toutes les étapes sont validées."
            print(f"Rien à lancer : {fin}")
        else:
            pc = " (POINT DE CONTRÔLE : attendre la réponse du participant)" if n in POINTS_DE_CONTROLE else ""
            print(f"Étape à lancer : {n} — {ETAPES[n]}{pc}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
