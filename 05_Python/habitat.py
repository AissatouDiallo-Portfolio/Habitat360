# Aissatou Diallo / Habitat360
"""Habitat360. Simulation reproductible, contrôles, stockage et évaluation temporelle.
Toutes les observations sont simulées. Aucune donnée personnelle.
Lancer python habitat.py --lac pour reconstruire les partitions Parquet détaillées.
"""

from pathlib import Path
import argparse, calendar, json, sqlite3, time
import numpy as np
import pandas as pd
from scipy.special import expit
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import average_precision_score, roc_auc_score, brier_score_loss
from threadpoolctl import threadpool_limits
import pyarrow as pa
import pyarrow.parquet as pq
import pyarrow.dataset as ds

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "07_Data"
N = 144
K = 12
SEED = 36025
AG = ["Belvédère", "Les Docks", "Ormeaux", "Prairies", "Rive Sud", "Vallons"]
# Coordonnées schématiques locales en mètres, sans correspondance cadastrale
CENTRES = [
    (2000, 5200),
    (5900, 5500),
    (9850, 5150),
    (2060, 1490),
    (6080, 1620),
    (10050, 1560),
]
NAMES = [
    "Aulnes",
    "Acacias",
    "Hêtres",
    "Frênes",
    "Pins",
    "Saules",
    "Charmes",
    "Jardins",
    "Mûriers",
    "Roseaux",
    "Platanes",
    "Tilleuls",
    "Érables",
    "Arches",
    "Lierres",
    "Peupliers",
    "Joncs",
    "Marronniers",
    "Amandiers",
    "Terrasses",
    "Magnolias",
    "Oliviers",
    "Lilas",
    "Balcons",
]


def estates():
    rng = np.random.default_rng(SEED)
    n = rng.integers(152, 325, N // 2)
    units = np.r_[n, 500 - n]
    rng.shuffle(units)
    a = np.arange(N) // 24
    r = np.arange(N) % 24
    age = rng.integers(5, 66, N)
    dpe = np.clip(np.rint(1.30 + age * 0.057 + rng.normal(0, 0.84, N)), 0, 6).astype(
        int
    )
    x, y = np.array([CENTRES[t] for t in a]).T
    return pd.DataFrame(
        dict(
            Site=np.arange(1, N + 1),
            Residence=["Les " + NAMES[j] + " " + str(i + 1) for i, j in zip(a, r)],
            Agence=np.array(AG)[a],
            X=x + (r % 6) * 502 - 1240 + rng.integers(-165, 166, N),
            Y=y + (r // 6) * 560 - 805 + rng.integers(-175, 176, N),
            Parc=units,
            AnneeBat=2025 - age,
            DPE=np.array(list("ABCDEFG"))[dpe],
            Surface=units * rng.integers(52, 79, N),
            LoyerBase=rng.integers(440, 715, N),
        )
    )


def generate(folder, detailed=False):
    rng = np.random.default_rng(7018)
    states = estates()
    a = np.arange(N) // 24
    n = states.Parc.to_numpy()
    homes = np.repeat(np.arange(N), n)
    eff = states.DPE.apply(lambda d: ord(d) - 65).to_numpy()
    fragility = rng.normal(0, 0.44, N)
    stress = rng.normal(0, 1, N)
    previous = np.zeros(N)
    months = []
    energy = []
    offset = 0
    for t, dt in enumerate(pd.date_range("2022-01-01", "2025-12-01", freq="MS")):
        year, m = dt.year, dt.month
        nd = calendar.monthrange(year, m)[1]
        period = year * 100 + m
        cold = np.cos((m - 1) * np.pi / 6)
        stress = 0.68 * stress + rng.normal(0, 0.71, N) - 0.32 * previous
        # Le signal du mois précède la panne. L'état latent ne sort pas du simulateur.
        adversity = stress + fragility + 0.13 * (eff - 3)
        p = expit(-3.65 + 1.05 * adversity + 0.24 * cold)
        rate = nd * len(homes)
        s = np.tile(homes, nd).astype("int16")
        flag = (rng.random(rate, dtype=np.float32) < p[s]).astype("uint8")
        wh = np.clip(
            (14 + 9 * cold + 1.9 * (eff[s] - 2) + rng.normal(0, 3, rate))
            * (1 - 0.48 * flag)
            * 1000,
            250,
            62000,
        ).astype("uint16")
        if detailed:
            out = folder / f"Annee={year}" / f"Mois={m:02d}"
            out.mkdir(parents=True, exist_ok=True)
            tab = pa.table(
                {
                    "Jour": np.repeat(np.arange(1, nd + 1, dtype="uint8"), len(homes)),
                    "Lot": np.tile(np.arange(1, len(homes) + 1, dtype="int32"), nd),
                    "Site": s + 1,
                    "Wh": wh.astype("int32"),
                    "Alerte": flag,
                }
            )
            pq.write_table(
                tab,
                out / "compteurs.parquet",
                compression="zstd",
                row_group_size=180000,
                use_dictionary=["Site", "Jour", "Lot"],
            )
        # Agrégation par lot mensuel. Le mode --lac relit et rapproche les partitions.
        l = np.bincount(s)
        alerts = np.bincount(s, flag).astype(int)
        total = np.bincount(s, wh).astype("int64")
        energy.append(
            pd.DataFrame(
                dict(
                    Periode=period,
                    Site=np.arange(1, N + 1),
                    Releves=l,
                    Alertes=alerts,
                    Wh=total,
                )
            )
        )
        work = np.clip(
            0.009
            + 0.0036 * (eff - 2)
            + 0.014 * (a == 1)
            + 0.009 * (a == 4)
            + 0.004 * (m < 4)
            + rng.normal(0, 0.005, N),
            0.002,
            0.09,
        )
        vacTech = rng.binomial(n, work)
        vacRot = rng.binomial(
            n - vacTech, 0.013 + 0.006 * (a == 2) + 0.009 * (m == 8) + 0.004 * (a == 1)
        )
        rent = states.LoyerBase.to_numpy() + 10 * (year - 2022)
        billed = (n - vacTech - vacRot) * rent
        unpaid = np.rint(
            billed
            * np.clip(
                0.018
                + 0.010 * (a == 4)
                + 0.003 * (a == 3)
                + 0.007 * (m == 1)
                + 0.001 * (year - 2022)
                + rng.normal(0, 0.008, N),
                0,
                0.085,
            )
        ).astype(int)
        budget = np.rint(
            (490 + 98 * eff)
            * n
            / 12
            * (1 + 0.027 * (year - 2022))
            * (1 + 0.17 * (m == 11) - 0.17 * (m == 2))
        ).astype(int)
        actual = np.rint(
            budget
            * np.clip(
                0.94
                + 0.10 * (a == 4)
                + 0.15 * (a == 1)
                + 0.07 * (eff >= 5)
                + 0.025 * (year - 2023)
                + rng.normal(0, 0.145, N),
                0.5,
                1.8,
            )
        ).astype(int)
        tickets = rng.poisson(
            n * (0.021 + 0.006 * eff + 0.013 * previous)
            + np.maximum(0, adversity) * 1.65
        )
        slow = rng.binomial(
            tickets,
            np.clip(
                0.135
                + 0.08 * (a == 1)
                + 0.06 * previous
                + 0.026 * np.maximum(adversity, 0),
                0,
                0.8,
            ),
        )
        complaints = rng.binomial(
            tickets, np.clip(0.18 + 0.12 * previous + 0.14 * (slow > 2), 0, 0.9)
        )
        # Etat de la chaufferie collective au mois courant
        months.append(
            pd.DataFrame(
                dict(
                    Periode=period,
                    Site=states.Site,
                    VacTravaux=vacTech,
                    VacRotation=vacRot,
                    Loyer=rent,
                    Facture=billed,
                    Encaisse=billed - unpaid,
                    Budget=budget,
                    Depense=actual,
                    Demandes=tickets,
                    Hors48h=slow,
                    Reclamations=complaints,
                    Panne=previous.astype(int),
                )
            )
        )
        # Probabilité de panne le mois suivant, y compris eau chaude en été.
        previous = rng.binomial(
            1,
            expit(
                -2.92
                + 1.32 * adversity
                + 0.71 * cold
                + 0.54 * previous
                + 0.58 * (eff >= 5)
            ),
        )
    base = pd.concat(months, ignore_index=True)
    meter = pd.concat(energy, ignore_index=True)
    if detailed:
        pieces = []
        for b in (
            ds.dataset(str(folder), partitioning="hive", format="parquet")
            .scanner(
                columns=["Annee", "Mois", "Site", "Wh", "Alerte"], batch_size=128000
            )
            .to_batches()
        ):
            ag = (
                b.to_pandas()
                .groupby(["Annee", "Mois", "Site"], as_index=False)
                .agg(
                    Wh=("Wh", "sum"), Releves=("Wh", "size"), Alertes=("Alerte", "sum")
                )
            )
            ag["Periode"] = ag.Annee * 100 + ag.Mois
            pieces.append(ag)
        roll = (
            pd.concat(pieces)
            .groupby(["Periode", "Site"])[["Releves", "Alertes", "Wh"]]
            .sum()
            .reset_index()
        )
        pd.testing.assert_frame_equal(roll, meter, check_dtype=False)
        meter = roll
    return states, base, meter


def audit(base):
    # Import volontairement dégradé : trois doublons et deux lignes incohérentes.
    ext = base.iloc[[61, 72]].copy()
    ext.iloc[0, ext.columns.get_loc("Site")] = 999
    ext.iloc[1, ext.columns.get_loc("Facture")] = -1
    raw = pd.concat([base, base.iloc[[42, 212, 507]], ext], ignore_index=True)
    raw["Motif"] = np.select(
        [
            ~raw.Site.between(1, N),
            ~raw.Encaisse.between(0, raw.Facture),
            raw.duplicated(["Site", "Periode"]),
        ],
        ["Site inconnu", "Montants invalides", "Doublon"],
        default="",
    )
    good = raw.loc[raw.Motif == ""].drop(columns="Motif").reset_index(drop=True)
    pd.testing.assert_frame_equal(good, base)
    return raw.drop(columns="Motif"), raw[raw.Motif != ""], good


def features(states, r, m):
    z = (
        r.merge(m, on=["Site", "Periode"], validate="1:1")
        .merge(states, on="Site", validate="m:1")
        .sort_values(["Site", "Periode"])
    )
    z["TauxAlerte"] = 100 * z.Alertes / z.Releves
    z["KwhJour"] = z.Wh / z.Releves / 1000
    z["Hiver"] = np.cos((z.Periode % 100 - 1) * np.pi / 6)
    z["Classe"] = z.DPE.map(dict(zip("ABCDEFG", range(7))))
    z["Age"] = z.Periode // 100 - z.AnneeBat
    z["Incidents100"] = 100 * z.Demandes / z.Parc
    z["Lents100"] = 100 * z.Hors48h / z.Parc
    cols = [
        "TauxAlerte",
        "KwhJour",
        "Incidents100",
        "Lents100",
        "Panne",
        "Classe",
        "Age",
        "Hiver",
    ]
    group = z.groupby("Site")
    for lag in [1, 2]:
        for col in ["TauxAlerte", "Incidents100", "Panne"]:
            key = col + "_" + str(lag)
            z[key] = group[col].shift(lag)
            cols.append(key)
    z["Cible"] = group.Panne.shift(-1)
    z["MoisCible"] = z.Periode.map(lambda m: m + 1 if m % 100 < 12 else m + 89)
    return (
        z.dropna(subset=cols).sort_values(["MoisCible", "Site"]).reset_index(drop=True),
        cols,
    )


def new_models():
    return {
        "Logistique": make_pipeline(StandardScaler(), LogisticRegression(max_iter=500)),
        "Gradient": HistGradientBoostingClassifier(
            max_iter=95,
            max_leaf_nodes=9,
            learning_rate=0.06,
            l2_regularization=2,
            early_stopping=False,
            random_state=SEED,
        ),
        "Neurones": make_pipeline(
            StandardScaler(),
            MLPClassifier(
                hidden_layer_sizes=(48, 24, 12),
                activation="relu",
                solver="adam",
                learning_rate_init=0.0025,
                batch_size=128,
                max_iter=100,
                random_state=SEED,
                early_stopping=True,
                validation_fraction=0.15,
                n_iter_no_change=10,
            ),
        ),
    }


def score(models, tr, ev, cols):
    pred = []
    for name, model in models.items():
        if tr is not None:
            model.fit(tr[cols], tr.Cible.astype(int))
        p = ev[["Site", "Periode", "MoisCible", "Cible"]].copy()
        p["Methode"] = name
        p["Score"] = model.predict_proba(ev[cols])[:, 1]
        p["Rang"] = (
            p.groupby("MoisCible")
            .Score.rank(ascending=False, method="first")
            .astype(int)
        )
        pred.append(p)
    return pd.concat(pred, ignore_index=True)


def quality(pred, split):
    data = []
    for name, p in pred.groupby("Methode", sort=False):
        y = p.Cible
        v = p.Score
        hits = int(y[p.Rang <= K].sum())
        count = int((p.Rang <= K).sum())
        actual = int(y.sum())
        data.append(
            dict(
                Jeu=split,
                Methode=name,
                AP=average_precision_score(y, v),
                AUC=roc_auc_score(y, v),
                Brier=brier_score_loss(y, v),
                Visites=count,
                Incidents=actual,
                Detectes=hits,
                Precision12=hits / count,
                Rappel12=hits / actual,
                Observations=len(y),
            )
        )
    return pd.DataFrame(data)


def model(states, m, e):
    z, cols = features(states, m, e)
    tr = z[z.MoisCible < 202401]
    val = z[z.MoisCible.between(202401, 202412)]
    test = z[z.MoisCible.between(202501, 202512)]
    assert (
        tr.MoisCible.max() < val.MoisCible.min()
        and val.MoisCible.max() < test.MoisCible.min()
    )
    assert len(val) == len(test) == 1728 and not test.Cible.isna().any()
    va = score(new_models(), tr, val, cols)
    v = quality(va, "Validation")
    best = v.sort_values(["Detectes", "AP"], ascending=False).iloc[0].Methode
    models = new_models()
    hold = score(models, pd.concat([tr, val]), test, cols)
    metrics = pd.concat([v, quality(hold, "Test")], ignore_index=True)
    metrics["Retenu"] = (metrics.Methode == best).astype(int)
    # Refit final, après le test. Chaque score de janvier n'utilise que les relevés à fin décembre.
    nxt = score({best: new_models()[best]}, z[z.Cible.notna()], z[z.Cible.isna()], cols)
    assert len(nxt) == N and nxt.MoisCible.eq(202601).all()
    alltest = hold[hold.Methode == best].copy()
    pred = pd.concat([alltest, nxt], ignore_index=True)
    pred["Cible"] = pred.Cible.fillna(-1).astype(int)
    pred["Score"] = pred.Score.round(8)
    metrics = metrics.round(8)
    return metrics, pred, hold, cols


def savecsv(frame, path):
    frame.to_csv(
        path,
        index=False,
        compression={"method": "gzip", "mtime": 0} if path.suffix == ".gz" else None,
    )


def run(lac=False):
    BASE.mkdir(parents=True, exist_ok=True)
    start = time.perf_counter()
    s, m, e = generate(ROOT / "lac", lac)
    print(
        f"{e.Releves.sum():,} relevés en {time.perf_counter()-start:.2f} secondes. Relecture Parquet : {lac}"
    )
    raw, bad, m = audit(m)
    assert len(m) == N * 48 and s.Parc.sum() == 36000 and e.Releves.sum() == 52596000
    assert not m[["Site", "Periode"]].duplicated().any()
    z = m.merge(s, on="Site")
    assert (z.Facture == z.Loyer * (z.Parc - z.VacTravaux - z.VacRotation)).all()
    assert (m.Hors48h <= m.Demandes).all() and (m.Encaisse <= m.Facture).all()
    with threadpool_limits(limits=1):
        metrics, pred, hold, cols = model(s, m, e)
    report = {
        "Sites": s,
        "Gestion": m,
        "Mesures": e,
        "Evaluation": metrics,
        "Previsions": pred,
    }
    dest = ROOT / "04_SQL"
    dest.mkdir(parents=True, exist_ok=True)
    dbpath = dest / "Habitat360.sqlite"
    with sqlite3.connect(dbpath) as db:
        db.executescript((dest / "01_schema.sql").read_text(encoding="utf-8"))
        for key, tab in report.items():
            tab.to_sql(key, db, index=False, if_exists="append")
            savecsv(tab, BASE / (key + ".csv.gz"))
        db.executescript((dest / "02_vues.sql").read_text(encoding="utf-8"))
        assert list(db.execute("PRAGMA foreign_key_check")) == []
        assert db.execute("SELECT count(*) FROM v_parc").fetchone()[0] == 6912
        print(db.execute("SELECT * FROM v_bilan ORDER BY Annee").fetchall())
    db.close()
    savecsv(bad, BASE / "Rejets.csv")
    savecsv(raw, BASE / "Import_brut.csv.gz")
    savecsv(hold.round(8), BASE / "Test_3_modeles.csv.gz")
    (BASE / "Variables.json").write_text(
        json.dumps(cols, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(metrics.to_string(index=False))
    return report


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "--lac",
        action="store_true",
        help="Matérialiser et relire toutes les partitions journalières",
    )
    run(p.parse_args().lac)
