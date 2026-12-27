<p><a href="https://aissatoudiallo-portfolio.github.io/Horizon-Group/"><img src="visuels/projets.png" width="129" alt="Mes projets"></a> &nbsp; <a href="https://aissatoudiallo-portfolio.github.io/Horizon-Group/#H3/video"><img src="visuels/lecture.png" width="154" alt="Vidéo Power BI"></a> <a href="09_Note/Habitat360_Synthese.pdf"><img src="visuels/fiche.png" width="147" alt="Synthèse PDF"></a> <a href="#fichiers-et-code"><img src="visuels/sources.png" width="162" alt="Fichiers et code"></a></p>

<img src="visuels/entete.jpg" width="100%" alt="Habitat360 · Quelles chaufferies visiter en priorité ?">

<table><tr><td width="43%"><a href="https://aissatoudiallo-portfolio.github.io/Horizon-Group/#H3/video"><img src="visuels/demo.jpg" width="100%" alt="Voir la vidéo Power BI · Habitat360"></a></td><td valign="middle"><strong>Sur les 205 pannes observées en 2025, le tri des alertes et la régression logistique en repèrent chacun 68. Seules 58 pannes figurent dans les deux sélections.</strong><br><br>Je conserverais le tri par fréquence d’alerte pendant douze semaines. Avec les techniciens, j’examinerais les sites qu’une seule méthode retient, en traitant les urgences à part.</td></tr></table>

| Logements | Relevés sur quatre ans | Visites par mois |
| :--- | :--- | :--- |
| **36 000** | **52,6 M** | **12** |

Aissatou Diallo · Données simulées · [Télécharger la vidéo MP4](https://github.com/AissatouDiallo-Portfolio/Habitat360/raw/refs/heads/main/14_Videos/H3_PowerBI_Aissatou_Diallo.mp4) · [Rapport détaillé](08_Analyse/Habitat360_Rapport.pdf)

## Ma démarche

Je rassemble quatre années de relevés pour 144 résidences. Pour chaque mois de 2025, je classe les sites d’après les informations disponibles le mois précédent et je compare les douze premières sélections de chaque méthode aux pannes observées.

**Point de vigilance**

Repérer une panne à l’avance ne garantit pas qu’une visite aurait permis de l’éviter.

## Fichiers et code

<a href="https://github.com/AissatouDiallo-Portfolio/Habitat360/archive/refs/heads/main.zip"><img src="visuels/zip.png" width="152" alt="Télécharger le projet complet en ZIP"></a>

Pour consulter les résultats sans logiciel supplémentaire, ouvrez la synthèse ou la vidéo. Pour explorer les mesures dans Power BI Desktop, décompressez le ZIP Power BI dans un dossier court et ouvrez **Aissatou_Diallo_H3.pbip** en conservant les dossiers associés. La vidéo illustre le fonctionnement attendu du rapport. Les contrôles locaux sont détaillés dans la [fiche de validation](17_Tests/Validation.pdf).

| Ressource | Contenu | Accès |
| --- | --- | --- |
| Synthèse | Décision proposée et principaux chiffres | [PDF](09_Note/Habitat360_Synthese.pdf) |
| Analyse détaillée | Hypothèses, résultats et limites | [PDF](08_Analyse/Habitat360_Rapport.pdf) |
| Power BI | Projet PBIP, modèle et fichiers associés | [ZIP](https://github.com/AissatouDiallo-Portfolio/Habitat360/raw/refs/heads/main/01_BI/H3_BI_Aissatou_Diallo.zip) |
| Guide Power BI | Ouverture du rapport et navigation | [PDF](01_BI/Guide/Guide.pdf) |
| Excel | Classeur de pilotage | [XLSX](https://github.com/AissatouDiallo-Portfolio/Habitat360/raw/refs/heads/main/03_Excel/Habitat360_Pilotage.xlsx) |
| Données Excel | Classeur source | [XLSX](https://github.com/AissatouDiallo-Portfolio/Habitat360/raw/refs/heads/main/03_Excel/Habitat360_Sources.xlsx) |
| SQL | 04_desaccords.sql | [SQL](04_SQL/04_desaccords.sql) |
| Contrôle SQL | Indicateurs de maintenance | [SQL](04_SQL/03_analyses.sql) |
| Base SQLite | Données et vues à interroger | [SQLite](https://github.com/AissatouDiallo-Portfolio/Habitat360/raw/refs/heads/main/04_SQL/Habitat360.sqlite) |
| Mesures DAX | Définition et calcul des indicateurs | [DAX](01_BI/DAX/Catalogue.dax) |
| Python | Préparation et analyse | [PY](05_Python/habitat.py) |
| Notebook | Étapes de calcul et interprétation | [IPYNB](05_Python/Habitat360.ipynb) |
| Modélisation | Comparaison de modèles et réseau de neurones | [PY](06_DL/Comparer.py) |
| Données | Dictionnaire.csv | [CSV](https://github.com/AissatouDiallo-Portfolio/Habitat360/raw/refs/heads/main/07_Data/Dictionnaire.csv) |
| Présentation | Support de restitution | [PPTX](https://github.com/AissatouDiallo-Portfolio/Habitat360/raw/refs/heads/main/10_Slides/Habitat360.pptx) |
| Contrôles | Vérifications effectuées et limites | [PDF](17_Tests/Validation.pdf) |
| Vidéo | Aperçu simulé du rapport Power BI | [MP4](https://github.com/AissatouDiallo-Portfolio/Habitat360/raw/refs/heads/main/14_Videos/H3_PowerBI_Aissatou_Diallo.mp4) |

## Vérifier le résultat

Dans Habitat360.sqlite, la requête 7 de 03_analyses.sql donne 205 pannes, 68 détections par méthode et 58 en commun. Le fichier 04_desaccords.sql permet de retrouver les choix qui divergent.

[Requêtes SQL](04_SQL) · [Scripts Python](05_Python) · [Données](07_Data) · [Documentation Power BI](01_BI) · [Tests](17_Tests)

---

© Aissatou Diallo · [Conditions de réutilisation](NOTICE.md) · [Mes projets](https://aissatoudiallo-portfolio.github.io/Horizon-Group/)
