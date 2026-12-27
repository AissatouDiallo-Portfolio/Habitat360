# Aissatou Diallo / Habitat360
"""Version Spark facultative. Lancer après habitat.py --lac.
Dans Fabric, appeler agreger(spark, chemin_lac, chemin_sortie) avec deux dossiers distincts.
Le dossier cible doit être neuf pour éviter l'écrasement de données existantes.
"""


def agreger(spark, source, sortie):
    from pyspark.sql import functions as F

    brut = spark.read.parquet(source)
    m = (
        brut.groupBy("Annee", "Mois", "Site")
        .agg(
            F.count("*").alias("Releves"),
            F.sum("Wh").alias("Wh"),
            F.sum("Alerte").alias("Alertes"),
        )
        .withColumn(
            "Periode", F.col("Annee").cast("int") * 100 + F.col("Mois").cast("int")
        )
        .cache()
    )
    check = m.agg(F.count("*"), F.sum("Releves"), F.sum("Wh"), F.sum("Alertes")).first()
    reference = (6912, 52596000, 845326578240, 2112138)
    if tuple(check) != reference:
        raise ValueError(
            "Les agrégats ne correspondent pas au jeu de référence : " + str(check)
        )
    m.repartition(4, "Annee").write.partitionBy("Annee").mode("errorifexists").parquet(
        sortie
    )
    m.unpersist()
    return tuple(check)


if __name__ == "__main__":
    from pathlib import Path
    from pyspark.sql import SparkSession

    base = Path(__file__).resolve().parents[1]
    spark = SparkSession.builder.appName("Habitat360").getOrCreate()
    try:
        print(
            agreger(spark, (base / "lac").as_uri(), (base / "agregats_spark").as_uri())
        )
    finally:
        spark.stop()
