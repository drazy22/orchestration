"""Tests du calcul de score et du coût de la douleur. Lancer : python3 -m pytest tests/ -q"""
import datetime as dt
import json
import pathlib
import sys

import pytest

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "skills" / "verdict-go-nogo" / "scripts"))
sys.path.insert(0, str(RACINE / "skills" / "carte-douleur" / "scripts"))

import cout_douleur  # noqa: E402
import score  # noqa: E402

AUJ = dt.date(2026, 12, 16)
PREUVE_B = {"niveau": "B", "lien": "https://exemple.test/avis-1", "date": "2026-11-02"}
PREUVE_A = {"niveau": "A", "lien": "https://exemple.test/precommande", "date": "2026-11-10"}


def projet(approche, notes, preuves=None, terrain=False):
    preuves = preuves or {}
    return {"approche": approche, "terrain_reussi": terrain,
            "criteres": {k: {"note": v, "preuves": preuves.get(k, [])} for k, v in notes.items()}}


def tout(approche, n, prouve=True):
    notes = {c: n for c in score.CRITERES if score.GRILLES[approche][c] > 0}
    preuves = {c: [PREUVE_B] for c in score.ELIMINATOIRES} if prouve else {}
    return projet(approche, notes, preuves)


def ligne(r, nom):
    return next(l for l in r["criteres"] if l["critere"] == nom)


# --- Règle 1 : plafond sans preuve -------------------------------------------

def test_plafond_sans_preuve():
    r = score.calculer(tout("D", 8, prouve=False), AUJ)
    assert ligne(r, "douleur")["retenu"] == 5
    assert "plafonné" in ligne(r, "douleur")["raison"]
    assert ligne(r, "differenciation")["retenu"] == 8  # non éliminatoire : pas de plafond


@pytest.mark.parametrize("preuve", [
    {"niveau": "C", "lien": "https://exemple.test/etude", "date": "2026-11-01"},
    {"niveau": "D", "lien": "https://exemple.test/chatgpt", "date": "2026-11-01"},
    {"niveau": "B", "lien": "", "date": "2026-11-01"},
    {"niveau": "B", "lien": "https://exemple.test/avis", "date": ""},
    {"niveau": "B", "lien": "https://exemple.test/avis", "date": "novembre"},
    {"niveau": "A", "lien": "https://exemple.test/avis", "date": "2027-01-01"},  # futur
])
def test_preuves_qui_ne_comptent_pas(preuve):
    p = tout("C", 8, prouve=False)
    p["criteres"]["douleur"]["preuves"] = [preuve]
    assert ligne(score.calculer(p, AUJ), "douleur")["retenu"] == 5


def test_preuve_valide_leve_le_plafond():
    p = tout("C", 8, prouve=False)
    p["criteres"]["douleur"]["preuves"] = [PREUVE_A]
    assert ligne(score.calculer(p, AUJ), "douleur")["retenu"] == 8


# --- Règle 2 : éliminatoire à 3 ou moins -------------------------------------

def test_eliminatoire_a_3_donne_stop_malgre_un_bon_total():
    p = tout("A", 10)
    p["criteres"]["acces_utilisateurs"]["note"] = 3
    r = score.calculer(p, AUJ)
    assert r["total"] >= 75
    assert r["verdict"] == "STOP"
    assert r["eliminatoires_declenches"] == ["acces_utilisateurs"]


def test_non_eliminatoire_a_3_ne_stoppe_pas():
    p = tout("A", 10)
    p["criteres"]["lien_porteur"]["note"] = 3
    assert score.calculer(p, AUJ)["verdict"] == "GO"


# --- Règle 3 : pénalité à 2 ou moins -----------------------------------------

def test_penalite_a_2():
    p = tout("C", 10)
    p["criteres"]["recurrence"]["note"] = 2  # 15 * 0,2 = 3 points, puis -5
    r = score.calculer(p, AUJ)
    assert r["penalites"] == 5
    assert r["total"] == 100 - 15 + 3 - 5


def test_penalite_cumulee_et_total_jamais_negatif():
    r = score.calculer(tout("D", 0, prouve=False), AUJ)
    assert r["penalites"] == 5 * 8
    assert r["total"] == 0
    assert r["verdict"] == "STOP"


def test_pas_de_penalite_a_3():
    p = tout("C", 10)
    p["criteres"]["recurrence"]["note"] = 3
    assert score.calculer(p, AUJ)["penalites"] == 0


# --- Règle 4 : seuils ----------------------------------------------------------

@pytest.mark.parametrize("total,verdict", [
    (54, "STOP"), (54.9, "STOP"), (55, "À RETRAVAILLER"), (74, "À RETRAVAILLER"),
    (74.9, "À RETRAVAILLER"), (75, "GO"), (100, "GO"), (0, "STOP"),
])
def test_seuils(total, verdict):
    assert score.verdict_depuis_total(total) == verdict


def test_seuil_75_atteint_par_le_calcul():
    # grille B : toutes les notes à 7,5 -> 75 points pile
    r = score.calculer(tout("B", 7.5), AUJ)
    assert r["total"] == 75 and r["verdict"] == "GO"


def test_seuil_74_et_55_atteints_par_le_calcul():
    p = tout("B", 7.5)
    p["criteres"]["lien_porteur"]["note"] = 6.5  # -1 point
    assert score.calculer(p, AUJ)["total"] == 74
    p2 = tout("B", 5.5)
    assert score.calculer(p2, AUJ)["total"] == 55
    assert score.calculer(p2, AUJ)["verdict"] == "À RETRAVAILLER"
    p2["criteres"]["lien_porteur"]["note"] = 4.5
    assert score.calculer(p2, AUJ)["total"] == 54
    assert score.calculer(p2, AUJ)["verdict"] == "STOP"


# --- Grilles -------------------------------------------------------------------

def test_grilles_font_100():
    for g in score.GRILLES.values():
        assert sum(g.values()) == 100


def test_grille_b_sans_ia_ni_differenciation():
    r = score.calculer(tout("B", 8), AUJ)
    noms = [l["critere"] for l in r["criteres"]]
    assert "ia_au_centre" not in noms
    assert "differenciation" not in noms


def test_grille_b_ignore_une_note_ia_fournie():
    p = tout("B", 8)
    p["criteres"]["ia_au_centre"] = {"note": 0}
    assert score.calculer(p, AUJ)["total"] == 80


def test_ia_au_centre_compte_seulement_en_d():
    for a in "ABC":
        assert score.GRILLES[a]["ia_au_centre"] == 0
    assert score.GRILLES["D"]["ia_au_centre"] == 15


# --- Règle 5 : confiance ------------------------------------------------------

def test_confiance():
    assert score.calculer(tout("C", 8, prouve=False), AUJ)["confiance"] == "faible"
    assert score.calculer(tout("C", 8), AUJ)["confiance"] == "moyenne"
    p = tout("C", 8)
    p["terrain_reussi"] = True
    assert score.calculer(p, AUJ)["confiance"] == "élevée"
    p["criteres"]["capacite_payer"]["preuves"] = []
    assert score.calculer(p, AUJ)["confiance"] == "faible"


# --- Règle 6 : leviers et sortie ----------------------------------------------

def test_leviers_tries_et_chiffres():
    r = score.calculer(tout("D", 6, prouve=False), AUJ)
    assert 1 <= len(r["leviers"]) <= 3
    gains = [l["gain_points"] for l in r["leviers"]]
    assert all(g > 0 for g in gains)
    assert all("total_apres" in l for l in r["leviers"])


def test_insister_ne_change_rien_un_fait_nouveau_si():
    p = tout("C", 8, prouve=False)
    p["criteres"]["douleur"]["note"] = 10  # le participant insiste
    avant = score.calculer(p, AUJ)
    assert ligne(avant, "douleur")["retenu"] == 5
    p["criteres"]["douleur"]["preuves"] = [PREUVE_B]  # fait nouveau
    assert score.calculer(p, AUJ)["total"] > avant["total"]


def test_markdown_contient_le_tableau():
    md = score.en_markdown(score.calculer(tout("A", 7), AUJ))
    assert "| Critère | Poids | Proposé | Retenu |" in md
    assert "Verdict" in md


@pytest.mark.parametrize("entree", [
    {"approche": "E", "criteres": {}},
    {"approche": "A", "criteres": {"douleur": {"note": 11}}},
    {"approche": "A", "criteres": {"douleur": {"note": "huit"}}},
    {"approche": "A", "criteres": {"inconnu": {"note": 5}}},
])
def test_entrees_invalides(entree):
    with pytest.raises(score.EntreeInvalide):
        score.calculer(entree, AUJ)


# --- Les exemples de la formation donnent le verdict attendu --------------------

ATTENDUS = {
    "A-copie-app": ("À RETRAVAILLER", 58, 66),
    "B-solution-interne": ("GO", 80, 88),
    "C-saas-automatise": ("GO", 75, 80),
    "D-saas-agentique": ("GO", 75, 80),
    "piege-stop-creativite": ("STOP", 0, 60),
    "piege-retravailler-traiteur": ("À RETRAVAILLER", 55, 74),
}


@pytest.mark.parametrize("nom", sorted(ATTENDUS))
def test_exemples(nom):
    entree = json.loads((RACINE / "tests" / "exemples" / f"{nom}.json").read_text(encoding="utf-8"))
    r = score.calculer(entree, AUJ)
    verdict, mini, maxi = ATTENDUS[nom]
    assert r["verdict"] == verdict
    assert mini <= r["total"] <= maxi


# --- cout_douleur ---------------------------------------------------------------

def test_douleur_exemple_d():
    r = cout_douleur.douleur_externe(3, 25, 49, fois_par_semaine=1, hypotheses=["cout_horaire"])
    assert r["cout_mensuel_eur"] == 325
    assert r["multiple"] == 6.6
    assert r["regle_3_fois"] == "tenue"
    assert r["hypotheses"] == ["cout_horaire"]


def test_douleur_regle_non_tenue_donne_le_prix_max():
    r = cout_douleur.douleur_externe(1, 20, 49, fois_par_mois=4)
    assert r["cout_mensuel_eur"] == 80
    assert r["regle_3_fois"] == "NON tenue"
    assert r["prix_max_pour_regle_eur"] == 27


def test_roi_interne_exemple_b():
    r = cout_douleur.roi_interne(6, 30, 25)
    assert r["gain_mensuel_eur"] == 180
    assert r["multiple"] == 7.2
    assert r["regle_3_fois"] == "tenue"


def test_roi_interne_plusieurs_personnes():
    assert cout_douleur.roi_interne(2, 30, 25, personnes=8)["gain_mensuel_eur"] == 480


def test_douleur_frequence_exclusive():
    with pytest.raises(ValueError):
        cout_douleur.douleur_externe(1, 20, 49)
    with pytest.raises(ValueError):
        cout_douleur.douleur_externe(1, 20, 49, fois_par_mois=2, fois_par_semaine=1)


def test_cli_score(capsys):
    chemin = RACINE / "tests" / "exemples" / "D-saas-agentique.json"
    assert score.main([str(chemin), "--md"]) == 0
    assert "Verdict GO" in capsys.readouterr().out
