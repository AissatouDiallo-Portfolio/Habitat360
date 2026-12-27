# Habitat360 | Contrôles hors Power BI Desktop

Aissatou Diallo / Habitat360

## Exécuté sur cette édition

- Base ouverte en lecture seule. Vérifications SQLite `integrity_check` et `foreign_key_check` sans anomalie. Les huit tests de `04_SQL/90_Recette.sql` renvoient chacun 1.
- Les données du modèle ont été décodées et comparées aux lignes des tableaux structurés d’Excel. Les valeurs numériques acceptent une tolérance absolue de 10⁻⁷ et relative de 10⁻¹².
- Le script `habitat.py` a été exécuté dans une copie distincte. Les cellules de code du carnet ont été rejouées dans l’ordre avec les assertions, puis le comparatif du dossier 06 a été exécuté.
- La structure du rapport comprend 11 pages dont 2 pages techniques, 246 conteneurs, 91 actions et 9 signets. Les cibles, les références et les coordonnées ont été vérifiées statiquement.
- Le modèle comporte 9 tables, 73 mesures et 7 relations. Le script standard contrôle le sens des filtres, la présence des clés et les chiffres des 6 périmètres locaux à partir des instantanés.

Les cinq tables sources Excel concordent avec les instantanés embarqués. La comparaison SQLite couvre les colonnes communes. L’étiquette du mois et le rang du témoin, ajoutés pour le rapport, sont contrôlés dans Excel. Le comparatif embarqué reprend les 5 184 scores du fichier de test. L’entraînement restitue leurs rangs et leurs probabilités à l’arrondi près. Les totaux des 52 596 000 relevés ont été reproduits par agrégation en mémoire. Le lac détaillé et l’exécution Spark restent facultatifs et n’ont pas été testés dans cette recette.

## Rejouer

Depuis la racine extraite, lancez `python 17_Tests/Verifier_structure.py` puis `python 17_Tests/Concordance.py`. Le premier script utilise la bibliothèque standard Python. Le second utilise les dépendances du dossier 05. Les journaux locaux sont regroupés sous `Controles_sources`.

## À faire dans Desktop

Après chargement des données, lancer les 15 contrôles de `01_BI/DAX/Verification.dax` dans la vue Requête DAX hors rôle. Comparer la sortie de `Perimetres.dax` aux références du fichier `Attendus_RLS.csv`. Refaire les essais dans le rapport via **Afficher comme**, un rôle à la fois. Vérifier les interactions, l’infobulle, les filtres de période, la réinitialisation et l’extraction. Enregistrer un PBIX puis le rouvrir sur une machine distincte.

La vérification structurelle ne calcule pas les expressions dans le moteur Microsoft et ne juge pas le rendu de l’écran. Aucun passage dans Desktop, test réel de RLS, calcul VBA ou contrôle d’un PBIX n’est revendiqué.
