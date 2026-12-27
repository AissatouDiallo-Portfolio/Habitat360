# Aissatou Diallo / Habitat360
"""Exécuter avec Python 3 dans le dossier extrait. Bibliothèque standard uniquement.
Vérifie le jeu de référence sans modifier la base ni relancer les modèles.
"""

import csv
import hashlib
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SQL = ROOT / "04_SQL"


def verifier(label, obtenu, attendu):
    if obtenu != attendu:
        raise ValueError(f"{label} : {obtenu} au lieu de {attendu}.")
    print(f"OK   {label}   {obtenu}")


def main():
    db = sqlite3.connect((SQL / "Habitat360.sqlite").as_uri() + "?mode=ro", uri=True)

    def ligne(q):
        return db.execute(q).fetchone()

    try:
        verifier("Intégrité SQLite", ligne("pragma integrity_check")[0], "ok")
        verifier(
            "Anomalies référentielles",
            db.execute("pragma foreign_key_check").fetchall(),
            [],
        )
        verifier(
            "Sites et logements",
            ligne("select count(*),sum(Parc) from Sites"),
            (144, 36000),
        )
        verifier(
            "Mois, lignes, relevés, alertes, Wh",
            ligne(
                "select count(distinct Periode),count(*),sum(Releves),sum(Alertes),sum(Wh) from v_parc"
            ),
            (48, 6912, 52596000, 2112138, 845326578240),
        )
        verifier(
            "Écart de rapprochement",
            ligne(
                "select sum(abs(Parc*Loyer-CoutTravaux-CoutRotation-Encaisse-Reste)) from v_parc"
            )[0],
            0,
        )
        verifier(
            "Montants 2025. Vacance travaux, rotation, facturation, reste, écart travaux",
            ligne(
                "select sum(CoutTravaux),sum(CoutRotation),sum(Facture),sum(Reste),sum(Ecart) from v_parc where Annee=2025"
            ),
            (4906483, 4083424, 256583473, 6117231, 1241290),
        )
        verifier(
            "Test 2025. Cas repérés",
            db.execute(
                "select Methode,Detectes from Evaluation where Jeu='Test' order by Methode"
            ).fetchall(),
            [("Gradient", 66), ("Logistique", 68), ("Neurones", 66)],
        )
        verifier(
            "Propositions de janvier à résultat inconnu",
            ligne(
                "select count(*) from v_visites where MoisCible=202601 and PanneObservee is null"
            )[0],
            12,
        )
        diff = db.execute(
            (SQL / "04_desaccords.sql").read_text(encoding="utf-8")
        ).fetchall()
        for methode in ["Alertes", "Logistique"]:
            det = [r[-2] for r in diff if r[-1] == methode]
            verifier(
                "Choix propres et cas trouvés par " + methode,
                (len(det), sum(det)),
                (20, 10),
            )
        for k, nb in [(6, 39), (12, 68), (18, 94), (24, 111)]:
            verifier(
                f"Cas de panne à {k} visites par mois",
                db.execute(
                    "select sum(Cible) from Previsions where Cible>=0 and Rang<=?", (k,)
                ).fetchone()[0],
                nb,
            )
    finally:
        db.close()
    with (ROOT / "07_Data" / "Manifeste_Parquet.csv").open(
        encoding="utf-8-sig"
    ) as f:
        m = list(csv.DictReader(f, delimiter=";"))
    verifier(
        "Manifeste. Partitions, relevés",
        (len(m), sum(int(r["Releves"]) for r in m)),
        (48, 52596000),
    )
    if (ROOT / "lac").is_dir():
        dif = []
        for r in m:
            file = ROOT / "lac" / r["Chemin"]
            if not file.is_file():
                raise FileNotFoundError(file)
            if hashlib.sha256(file.read_bytes()).hexdigest() != r["SHA256"]:
                dif.append(r["Chemin"])
        print(
            len(dif),
            "fichier(s) différent(s) du manifeste. Une modification de la compression peut changer les octets.",
        )
    else:
        print(
            "Le détail Parquet reste facultatif. Pour le matérialiser, lancer habitat.py --lac dans une copie du projet."
        )


if __name__ == "__main__":
    main()
