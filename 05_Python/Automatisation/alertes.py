# Aissatou Diallo / Habitat360
"""Génère trois fichiers locaux à partir de SQLite. Aucun envoi."""

import sqlite3, csv, sys
from pathlib import Path

out = Path(__file__).resolve().parent


def export(db, q, args, file):
    r = db.execute(q, args)
    data = r.fetchall()
    with (out / file).open("w", encoding="utf-8-sig", newline="") as f:
        wr = csv.writer(f, delimiter=";")
        wr.writerow([i[0] for i in r.description])
        wr.writerows(data)
    return len(data)


if __name__ == "__main__":
    mois = int(sys.argv[1]) if len(sys.argv) > 1 else 202601
    with sqlite3.connect(
        (out.parent.parent / "04_SQL" / "Habitat360.sqlite").as_uri() + "?mode=ro",
        uri=True,
    ) as db:
        if (
            db.execute(
                "select count(*) from v_visites where moisCible=?", (mois,)
            ).fetchone()[0]
            != 12
        ):
            sys.exit("Choisir un mois cible entre 202501 et 202601.")
        print(
            export(
                db,
                """select MoisCible||'-'||Site as Cle, Rang,Site,Agence,Residence,DPE,
            round(Score*100,2) ScorePct, TauxAlerte as AlertesPct, 'A valider' as Statut
            from v_visites where MoisCible=? order by Rang""",
                (mois,),
                f"Visites_{mois}.csv",
            ),
            "visites",
        )
        print(
            export(
                db,
                """select Agence,sum(Budget) Budget,sum(Depense) Depense,sum(Ecart) Ecart,
            round(100.*sum(Ecart)/sum(Budget),2) EcartPct from v_parc
            where Annee=2025 group by Agence having sum(Ecart)>sum(Budget)*0.05 order by Ecart desc""",
                (),
                "Depassements_2025.csv",
            ),
            "agences au-delà de 5 %",
        )
        print(
            export(
                db,
                (out.parent.parent / "04_SQL" / "04_desaccords.sql").read_text(
                    encoding="utf-8"
                ),
                (),
                "Desaccords_2025.csv",
            ),
            "sélections propres à une seule méthode",
        )
