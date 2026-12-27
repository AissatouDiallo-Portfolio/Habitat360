# Aissatou Diallo / Habitat360
"""Réentraîne les trois candidats. Contrôle les scores publiés et étudie les capacités.
Exécution : python Comparer.py. La base est ouverte en lecture seule.
"""

import sys, sqlite3
from contextlib import closing
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.metrics import average_precision_score, brier_score_loss
from threadpoolctl import threadpool_limits

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parent / "05_Python"))
from habitat import model, BASE, ROOT


def comparer():
    with closing(
        sqlite3.connect(
            (ROOT / "04_SQL/Habitat360.sqlite").as_uri() + "?mode=ro", uri=True
        )
    ) as db:
        # Les périodes ne sont sélectionnées qu'après construction des retards.
        s, g, m = [
            pd.read_sql_query(f"SELECT * FROM {t}", db)
            for t in ("Sites", "Gestion", "Mesures")
        ]
    with threadpool_limits(limits=1):
        bilan, regression, detail, variables = model(s, g, m)
    cle = ["Site", "Periode", "MoisCible", "Methode"]
    reference = pd.read_csv(BASE / "Test_3_modeles.csv.gz")
    controle = reference.merge(
        detail, on=cle, suffixes=("_archive", ""), validate="1:1"
    )
    assert len(controle) == len(detail) == len(reference) == 5184
    np.testing.assert_allclose(
        controle.Score, controle.Score_archive, rtol=0, atol=5.1e-9
    )
    assert controle.Rang.eq(controle.Rang_archive).all()
    assert controle.Cible.eq(controle.Cible_archive).all()
    assert not regression.loc[regression.MoisCible.eq(202601), "Cible"].ne(-1).any()
    assert detail.MoisCible.between(202501, 202512).all()
    regle = regression.loc[regression.Cible.ge(0)].merge(
        m, on=["Site", "Periode"], validate="1:1"
    )
    regle = regle.sort_values(["MoisCible", "Site"])
    regle["Methode"] = "Alertes"
    regle["Score"] = regle.Alertes / regle.Releves
    regle["Rang"] = regle.groupby("MoisCible").Score.rank(
        ascending=False, method="first"
    )
    test = pd.concat([detail, regle[detail.columns]], ignore_index=True)
    test = test.merge(s[["Site", "Agence"]], on="Site", validate="m:1")
    rows = []
    for methode, cases in test.groupby("Methode"):
        for capacite in [6, 12, 18, 24]:
            assert (cases.Rang <= capacite).sum() == capacite * 12
            # On ne recalcule jamais les rangs après filtrage d'une agence.
            for agence, sous in [("Parc", cases), *list(cases.groupby("Agence"))]:
                v = sous.Rang.le(capacite)
                y = sous.Cible
                prises = int(y[v].sum())
                rows.append(
                    dict(
                        Methode=methode,
                        Agence=agence,
                        Capacite=capacite,
                        Visites=int(v.sum()),
                        Incidents=int(y.sum()),
                        Detectes=prises,
                        Non_reperes=int(y.sum()) - prises,
                        Precision=prises / v.sum() if v.sum() else np.nan,
                        Rappel=prises / y.sum() if y.sum() else np.nan,
                        AP=(
                            average_precision_score(y, sous.Score)
                            if y.sum()
                            else np.nan
                        ),
                        Brier=(
                            brier_score_loss(y, sous.Score)
                            if methode != "Alertes"
                            else np.nan
                        ),
                    )
                )
    return pd.DataFrame(rows), bilan


if __name__ == "__main__":
    capacites, bilan = comparer()
    for nom, table in [("Capacites", capacites), ("Validation_et_test", bilan)]:
        table.to_csv(
            ICI / (nom + ".csv"),
            sep=";",
            encoding="utf-8-sig",
            decimal=",",
            index=False,
            float_format="%.8f",
        )
    print(
        capacites[(capacites.Agence == "Parc") & (capacites.Capacite == 12)].to_string(
            index=False
        )
    )
