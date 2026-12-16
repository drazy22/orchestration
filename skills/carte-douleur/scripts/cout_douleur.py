#!/usr/bin/env python3
"""Calcule le coût mensuel d'une douleur (externe) ou le ROI d'un outil interne (approche B).

Le calcul est fait ici, jamais de tête. Tout chiffre marqué hypothèse le reste dans la sortie.

Externe (A, C, D) :
    python3 cout_douleur.py externe --heures-par-fois 3 --fois-par-semaine 1 \
        --cout-horaire 25 --prix 49 --hypothese cout_horaire
    (ou --fois-par-mois 4 au lieu de --fois-par-semaine)

Interne (B) :
    python3 cout_douleur.py interne --heures-perdues-mois 6 --cout-horaire 30 \
        --personnes 1 --cout-outil 25

Ajoute --json pour une sortie JSON.
"""
from __future__ import annotations

import argparse
import json
import sys

SEMAINES_PAR_MOIS = 52 / 12  # 4,33
MULTIPLE_MINIMUM = 3


def _positif(nom: str, valeur: float) -> float:
    if valeur is None or valeur < 0:
        raise ValueError(f"{nom} doit être un nombre positif ou nul")
    return float(valeur)


def douleur_externe(heures_par_fois: float, cout_horaire: float, prix: float,
                    fois_par_mois: float | None = None, fois_par_semaine: float | None = None,
                    hypotheses: list[str] | None = None) -> dict:
    if (fois_par_mois is None) == (fois_par_semaine is None):
        raise ValueError("donne soit fois_par_mois, soit fois_par_semaine (un seul des deux)")
    _positif("heures_par_fois", heures_par_fois)
    _positif("cout_horaire", cout_horaire)
    _positif("prix", prix)
    if fois_par_semaine is not None:
        frequence = _positif("fois_par_semaine", fois_par_semaine) * SEMAINES_PAR_MOIS
    else:
        frequence = _positif("fois_par_mois", fois_par_mois)
    heures_mois = heures_par_fois * frequence
    cout_mensuel = heures_mois * cout_horaire
    multiple = cout_mensuel / prix if prix > 0 else None
    regle = multiple is not None and multiple >= MULTIPLE_MINIMUM
    return {
        "mode": "externe",
        "frequence_mois": round(frequence, 2),
        "heures_mois": round(heures_mois, 1),
        "cout_mensuel_eur": round(cout_mensuel),
        "prix_eur": prix,
        "multiple": round(multiple, 1) if multiple is not None else None,
        "regle_3_fois": "tenue" if regle else "NON tenue",
        "prix_max_pour_regle_eur": round(cout_mensuel / MULTIPLE_MINIMUM),
        "hypotheses": sorted(set(hypotheses or [])),
    }


def roi_interne(heures_perdues_mois: float, cout_horaire: float, cout_outil: float,
                personnes: int = 1, hypotheses: list[str] | None = None) -> dict:
    _positif("heures_perdues_mois", heures_perdues_mois)
    _positif("cout_horaire", cout_horaire)
    _positif("cout_outil", cout_outil)
    if personnes < 1:
        raise ValueError("personnes doit valoir au moins 1")
    gain = heures_perdues_mois * cout_horaire * personnes
    multiple = gain / cout_outil if cout_outil > 0 else None
    regle = multiple is None or multiple >= MULTIPLE_MINIMUM
    return {
        "mode": "interne",
        "heures_recuperees_mois": round(heures_perdues_mois * personnes, 1),
        "gain_mensuel_eur": round(gain),
        "cout_outil_eur": cout_outil,
        "multiple": round(multiple, 1) if multiple is not None else None,
        "regle_3_fois": "tenue" if regle else "NON tenue",
        "hypotheses": sorted(set(hypotheses or [])),
    }


def phrase(r: dict) -> str:
    hyp = f" [hypothèse : {', '.join(r['hypotheses'])}]" if r["hypotheses"] else ""
    if r["mode"] == "externe":
        texte = (f"La douleur coûte {r['cout_mensuel_eur']} €/mois ({r['heures_mois']} h/mois). "
                 f"Prix envisagé {r['prix_eur']:g} € : multiple {r['multiple']}, règle des 3 fois "
                 f"{r['regle_3_fois']}.")
        if r["regle_3_fois"] != "tenue":
            texte += (f" Pour la tenir, prix max {r['prix_max_pour_regle_eur']} €, "
                      "ou une douleur plus chère chez la même cible.")
    else:
        texte = (f"L'outil récupère {r['heures_recuperees_mois']} h/mois, soit {r['gain_mensuel_eur']} €/mois, "
                 f"pour {r['cout_outil_eur']:g} €/mois de coût : multiple {r['multiple']}, "
                 f"règle des 3 fois {r['regle_3_fois']}.")
    return texte + hyp


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Coût de la douleur ou ROI interne")
    sous = p.add_subparsers(dest="mode", required=True)
    e = sous.add_parser("externe")
    e.add_argument("--heures-par-fois", type=float, required=True)
    g = e.add_mutually_exclusive_group(required=True)
    g.add_argument("--fois-par-mois", type=float)
    g.add_argument("--fois-par-semaine", type=float)
    e.add_argument("--cout-horaire", type=float, required=True)
    e.add_argument("--prix", type=float, required=True)
    i = sous.add_parser("interne")
    i.add_argument("--heures-perdues-mois", type=float, required=True)
    i.add_argument("--cout-horaire", type=float, required=True)
    i.add_argument("--personnes", type=int, default=1)
    i.add_argument("--cout-outil", type=float, required=True)
    for sp in (e, i):
        sp.add_argument("--hypothese", action="append", default=[],
                        help="nom d'un chiffre non confirmé (répéter si plusieurs)")
        sp.add_argument("--json", action="store_true")
    a = p.parse_args(argv)
    try:
        if a.mode == "externe":
            r = douleur_externe(a.heures_par_fois, a.cout_horaire, a.prix, a.fois_par_mois,
                                a.fois_par_semaine, a.hypothese)
        else:
            r = roi_interne(a.heures_perdues_mois, a.cout_horaire, a.cout_outil, a.personnes,
                            a.hypothese)
    except ValueError as err:
        print(f"ERREUR : {err}", file=sys.stderr)
        return 2
    print(json.dumps(r, ensure_ascii=False, indent=2) if a.json else phrase(r))
    return 0


if __name__ == "__main__":
    sys.exit(main())
