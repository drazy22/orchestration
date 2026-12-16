#!/usr/bin/env python3
"""Calcule le score GO / NO GO d'un projet. Le modèle propose des notes, ce script décide.

Usage :
    python3 score.py entree.json            # sortie JSON
    python3 score.py entree.json --md       # sortie tableau Markdown
    cat entree.json | python3 score.py -    # lecture sur l'entrée standard

Format d'entrée :
{
  "approche": "A" | "B" | "C" | "D",
  "terrain_reussi": false,                 # au moins un test terrain réussi ?
  "criteres": {
    "douleur": {"note": 8, "preuves": [{"niveau": "B", "lien": "https://...", "date": "2026-11-02"}]},
    "capacite_payer": {...}, "acces_utilisateurs": {...}, "differenciation": {...},
    "ia_au_centre": {...}, "faisabilite_30j": {...}, "recurrence": {...}, "lien_porteur": {...}
  }
}
Un critère absent compte pour une note de 0. Un critère de poids 0 dans la grille est ignoré.

Ce que le script vérifie dans une preuve : niveau A ou B, lien http(s), date AAAA-MM-JJ
qui n'est pas dans le futur. Il ne vérifie PAS que la preuve est vraie : c'est le travail
du participant (et de chasse-preuves).
"""
from __future__ import annotations

import argparse
import copy
import datetime as dt
import json
import sys

CRITERES = [
    "douleur",
    "capacite_payer",
    "acces_utilisateurs",
    "differenciation",
    "ia_au_centre",
    "faisabilite_30j",
    "recurrence",
    "lien_porteur",
]

LIBELLES = {
    "douleur": "Douleur",
    "capacite_payer": "Capacité à payer",
    "acces_utilisateurs": "Accès aux utilisateurs",
    "differenciation": "Différenciation",
    "ia_au_centre": "IA au centre",
    "faisabilite_30j": "Faisable en 30 jours (V1)",
    "recurrence": "Récurrence du besoin",
    "lien_porteur": "Lien du porteur avec le sujet",
}

LIBELLES_B = {"douleur": "Coût de la tâche", "capacite_payer": "ROI ≥ 3× le coût de l'outil"}

ELIMINATOIRES = {"douleur", "capacite_payer", "acces_utilisateurs"}

GRILLES = {
    "A": {"douleur": 20, "capacite_payer": 15, "acces_utilisateurs": 15, "differenciation": 15,
          "ia_au_centre": 0, "faisabilite_30j": 15, "recurrence": 10, "lien_porteur": 10},
    "B": {"douleur": 25, "capacite_payer": 20, "acces_utilisateurs": 10, "differenciation": 0,
          "ia_au_centre": 0, "faisabilite_30j": 20, "recurrence": 15, "lien_porteur": 10},
    "C": {"douleur": 20, "capacite_payer": 15, "acces_utilisateurs": 15, "differenciation": 10,
          "ia_au_centre": 0, "faisabilite_30j": 15, "recurrence": 15, "lien_porteur": 10},
    "D": {"douleur": 20, "capacite_payer": 15, "acces_utilisateurs": 15, "differenciation": 10,
          "ia_au_centre": 15, "faisabilite_30j": 10, "recurrence": 10, "lien_porteur": 5},
}

SEUIL_GO = 75
SEUIL_RETRAVAILLER = 55
PLAFOND_SANS_PREUVE = 5
SEUIL_ELIMINATOIRE = 3
SEUIL_PENALITE = 2
PENALITE = 5

for _g, _poids in GRILLES.items():
    assert sum(_poids.values()) == 100, f"grille {_g} != 100"


class EntreeInvalide(ValueError):
    pass


def preuve_valide(preuve: dict, aujourd_hui: dt.date | None = None) -> bool:
    """Une preuve compte si : niveau A ou B, lien http(s), date ISO passée ou du jour."""
    aujourd_hui = aujourd_hui or dt.date.today()
    if not isinstance(preuve, dict):
        return False
    if str(preuve.get("niveau", "")).strip().upper() not in {"A", "B"}:
        return False
    lien = str(preuve.get("lien", "")).strip()
    if not (lien.startswith("http://") or lien.startswith("https://")) or len(lien) < 12:
        return False
    try:
        date = dt.date.fromisoformat(str(preuve.get("date", "")).strip())
    except ValueError:
        return False
    return date <= aujourd_hui


def a_preuve_ab(critere: dict, aujourd_hui: dt.date | None = None) -> bool:
    return any(preuve_valide(p, aujourd_hui) for p in critere.get("preuves", []) or [])


def verdict_depuis_total(total: float) -> str:
    if total >= SEUIL_GO:
        return "GO"
    if total >= SEUIL_RETRAVAILLER:
        return "À RETRAVAILLER"
    return "STOP"


def _lire_note(nom: str, critere: dict) -> float:
    note = critere.get("note", 0)
    if isinstance(note, bool) or not isinstance(note, (int, float)):
        raise EntreeInvalide(f"note non numérique pour {nom} : {note!r}")
    if note < 0 or note > 10:
        raise EntreeInvalide(f"note hors de 0-10 pour {nom} : {note}")
    return float(note)


def calculer(entree: dict, aujourd_hui: dt.date | None = None, avec_leviers: bool = True) -> dict:
    approche = str(entree.get("approche", "")).strip().upper()
    if approche not in GRILLES:
        raise EntreeInvalide(f"approche inconnue : {approche!r} (attendu A, B, C ou D)")
    grille = GRILLES[approche]
    criteres_entree = entree.get("criteres", {}) or {}
    inconnus = set(criteres_entree) - set(CRITERES)
    if inconnus:
        raise EntreeInvalide(f"critères inconnus : {sorted(inconnus)}")

    lignes = []
    brut = 0.0
    penalites = 0
    stop_eliminatoire = []
    for nom in CRITERES:
        poids = grille[nom]
        if poids == 0:
            continue
        critere = criteres_entree.get(nom, {}) or {}
        propose = _lire_note(nom, critere)
        retenu = propose
        raisons = []
        eliminatoire = nom in ELIMINATOIRES
        prouve = a_preuve_ab(critere, aujourd_hui)
        if eliminatoire and propose > PLAFOND_SANS_PREUVE and not prouve:
            retenu = float(PLAFOND_SANS_PREUVE)
            raisons.append("plafonné à 5 : pas de preuve A ou B avec lien et date")
        if eliminatoire and retenu <= SEUIL_ELIMINATOIRE:
            stop_eliminatoire.append(nom)
            raisons.append("éliminatoire à 3 ou moins : STOP")
        if retenu <= SEUIL_PENALITE:
            penalites += PENALITE
            raisons.append("note à 2 ou moins : -5 points")
        points = retenu / 10 * poids
        brut += points
        lignes.append({
            "critere": nom,
            "libelle": LIBELLES_B.get(nom, LIBELLES[nom]) if approche == "B" else LIBELLES[nom],
            "poids": poids,
            "eliminatoire": eliminatoire,
            "propose": propose,
            "retenu": retenu,
            "points": round(points, 1),
            "preuve_ab": prouve,
            "raison": " ; ".join(raisons),
        })

    total = round(max(0.0, brut - penalites), 1)
    verdict = "STOP" if stop_eliminatoire else verdict_depuis_total(total)

    preuve_douleur = a_preuve_ab(criteres_entree.get("douleur", {}) or {}, aujourd_hui)
    preuve_payer = a_preuve_ab(criteres_entree.get("capacite_payer", {}) or {}, aujourd_hui)
    if not (preuve_douleur and preuve_payer):
        confiance = "faible"
    elif entree.get("terrain_reussi") is True:
        confiance = "élevée"
    else:
        confiance = "moyenne"

    resultat = {
        "approche": approche,
        "total": total,
        "verdict": verdict,
        "confiance": confiance,
        "penalites": penalites,
        "eliminatoires_declenches": stop_eliminatoire,
        "criteres": lignes,
    }
    if avec_leviers:
        resultat["leviers"] = calculer_leviers(entree, resultat, aujourd_hui)
    return resultat


def calculer_leviers(entree: dict, resultat: dict, aujourd_hui: dt.date | None = None) -> list:
    """Teste une action à la fois et garde les 3 qui rapportent le plus de points."""
    candidats = []
    for ligne in resultat["criteres"]:
        nom = ligne["critere"]
        variante = copy.deepcopy(entree)
        critere = variante.setdefault("criteres", {}).setdefault(nom, {})
        if ligne["eliminatoire"] and ligne["propose"] > ligne["retenu"]:
            action = f"Apporter une preuve A ou B datée et liée sur « {ligne['libelle']} »"
            critere.setdefault("preuves", []).append({
                "niveau": "B", "lien": "https://preuve-a-trouver.exemple", "date": "2000-01-01"})
        elif ligne["retenu"] < 10:
            nouvelle = min(10.0, ligne["retenu"] + 2)
            action = (f"Gagner 2 points sur « {ligne['libelle']} » "
                      f"({ligne['retenu']:g} → {nouvelle:g}) avec un fait nouveau")
            critere["note"] = nouvelle
            if ligne["eliminatoire"] and nouvelle > PLAFOND_SANS_PREUVE and not ligne["preuve_ab"]:
                action += " et une preuve A ou B"
                critere.setdefault("preuves", []).append({
                    "niveau": "B", "lien": "https://preuve-a-trouver.exemple", "date": "2000-01-01"})
        else:
            continue
        apres = calculer(variante, aujourd_hui, avec_leviers=False)
        gain = round(apres["total"] - resultat["total"], 1)
        if gain <= 0 and apres["verdict"] == resultat["verdict"]:
            continue
        candidats.append({
            "action": action,
            "gain_points": gain,
            "total_apres": apres["total"],
            "verdict_apres": apres["verdict"],
        })
    candidats.sort(key=lambda c: (c["verdict_apres"] != resultat["verdict"], c["gain_points"]),
                   reverse=True)
    return candidats[:3]


def en_markdown(r: dict) -> str:
    lignes = [
        f"**Approche {r['approche']} — Score {r['total']:g}/100 — Verdict {r['verdict']} — "
        f"Confiance {r['confiance']}**",
        "",
        "| Critère | Poids | Proposé | Retenu | Points | Raison |",
        "|---|---|---|---|---|---|",
    ]
    for l in r["criteres"]:
        nom = l["libelle"] + (" (élim.)" if l["eliminatoire"] else "")
        lignes.append(f"| {nom} | {l['poids']} | {l['propose']:g} | {l['retenu']:g} | "
                      f"{l['points']:g} | {l['raison'] or '—'} |")
    if r["penalites"]:
        lignes.append(f"\nPénalités : -{r['penalites']} points.")
    if r.get("leviers"):
        lignes.append("\n**Les 3 leviers qui rapportent le plus**")
        for i, lev in enumerate(r["leviers"], 1):
            lignes.append(f"{i}. {lev['action']} : +{lev['gain_points']:g} points "
                          f"(→ {lev['total_apres']:g}, {lev['verdict_apres']})")
    return "\n".join(lignes)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Score GO / NO GO (le code décide)")
    parser.add_argument("entree", help="fichier JSON, ou - pour l'entrée standard")
    parser.add_argument("--md", action="store_true", help="sortie en tableau Markdown")
    args = parser.parse_args(argv)
    try:
        texte = sys.stdin.read() if args.entree == "-" else open(args.entree, encoding="utf-8").read()
        resultat = calculer(json.loads(texte))
    except (OSError, json.JSONDecodeError, EntreeInvalide) as e:
        print(f"ERREUR : {e}", file=sys.stderr)
        return 2
    print(en_markdown(resultat) if args.md else json.dumps(resultat, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
