#!/usr/bin/env python3
"""Lance une commande N fois et compte les échecs. Pour les bugs rares (écran blanc, crash au démarrage).

Usage :
  python3 boucle_lancements.py --lancer "CMD" [--verifier "CMD"] [--arreter "CMD"] [-n 300] [--delai 20] [--journal dossier]
  python3 boucle_lancements.py --taille 0.01          # combien de lancements faut-il pour un bug à 1 % ?

--lancer   : commande qui démarre l'app. Seule, son code retour décide (0 = succès).
--verifier : si donnée, lancée après --lancer ; son code retour décide (0 = succès, autre = échec).
             C'est elle qui détecte l'écran blanc (ex. un script qui lit le titre de la fenêtre,
             un test Playwright/Electron, une capture comparée, un grep dans le log de l'app).
--arreter  : commande lancée après chaque essai pour fermer l'app (ex. pkill -f MonApp).
Chaque essai écrit sa sortie dans le journal : on garde les preuves des échecs.
"""
import argparse, math, os, subprocess, sys, time


def taille_echantillon(p):
    """Lancements pour voir au moins une fois un bug de taux p (95 %), et pour conclure qu'un correctif marche."""
    voir = math.ceil(math.log(0.05) / math.log(1 - p))
    conclure = math.ceil(5 / p)  # 0 échec sur 5/p essais : moins de 1 % de chance que le bug soit encore là au même taux
    return voir, conclure


def intervalle(k, n):
    """Intervalle de Wilson 95 % sur le taux d'échec."""
    if n == 0:
        return 0.0, 1.0
    z = 1.96
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    m = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, c - m), min(1.0, c + m)


def run(cmd, delai):
    t = time.time()
    try:
        r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=delai)
        return r.returncode, (r.stdout + r.stderr), time.time() - t
    except subprocess.TimeoutExpired as e:
        sortie = (e.stdout or b"") + (e.stderr or b"")
        if isinstance(sortie, bytes):
            sortie = sortie.decode(errors="replace")
        return 124, sortie + "\n[délai dépassé]", time.time() - t


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--lancer")
    a.add_argument("--verifier")
    a.add_argument("--arreter")
    a.add_argument("-n", type=int, default=300)
    a.add_argument("--delai", type=float, default=30, help="secondes max par commande")
    a.add_argument("--pause", type=float, default=0.5, help="secondes entre deux essais")
    a.add_argument("--journal", default="qa-boucle")
    a.add_argument("--taille", type=float, help="taux estimé (ex. 0.01) : affiche la taille d'échantillon et sort")
    o = a.parse_args()

    if o.taille:
        voir, conclure = taille_echantillon(o.taille)
        print(f"Taux estimé {o.taille:.2%} : {voir} lancements pour le voir au moins une fois (95 %).")
        print(f"Après correctif : 0 échec sur {conclure} lancements pour conclure qu'il est corrigé.")
        return 0
    if not o.lancer:
        a.error("--lancer est obligatoire (ou --taille)")

    os.makedirs(o.journal, exist_ok=True)
    echecs = []
    for i in range(1, o.n + 1):
        code, sortie, duree = run(o.lancer, o.delai)
        if o.verifier and code == 0:
            code, s2, d2 = run(o.verifier, o.delai)
            sortie += "\n--- vérification ---\n" + s2
            duree += d2
        if o.arreter:
            run(o.arreter, o.delai)
        ok = code == 0
        if not ok:
            echecs.append(i)
            with open(os.path.join(o.journal, f"echec-{i:04d}.log"), "w") as f:
                f.write(f"essai {i} · code {code} · {duree:.1f}s\n{sortie}")
        print(f"{i:4d}/{o.n} {'OK   ' if ok else 'ECHEC'} {duree:5.1f}s", flush=True)
        time.sleep(o.pause)

    k, n = len(echecs), o.n
    bas, haut = intervalle(k, n)
    print(f"\nBilan : {k} échecs sur {n} lancements = {k / n:.2%} (intervalle 95 % : {bas:.2%} à {haut:.2%})")
    print(f"Essais en échec : {echecs[:50]}{' …' if k > 50 else ''}")
    print(f"Journaux des échecs : {os.path.abspath(o.journal)}/")
    if k == 0:
        print(f"0 échec ne prouve pas l'absence de bug : au mieux, taux réel < {3 / n:.2%} (règle de trois).")
    return 1 if k else 0


if __name__ == "__main__":
    sys.exit(main())
