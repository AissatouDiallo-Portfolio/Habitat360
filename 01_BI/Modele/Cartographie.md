# Habitat360 | Chemins de filtre

Aissatou Diallo / Habitat360

Les flèches suivent la propagation depuis les tables de référence vers le détail. Une flèche pointillée indique une relation inactive. Les paramètres de scénario peuvent rester sans relation physique.

```mermaid
flowchart LR
  T2["Calendrier"] --> T1["Mensuel"]
  T0["Sites"] --> T1["Mensuel"]
  T0["Sites"] --> T4["Previsions"]
  T0["Sites"] --> T8["Comparatif"]
  T2["Calendrier"] --> T8["Comparatif"]
  T2["Calendrier"] --> T4["Previsions"]
  T2["Calendrier"] -.-> T4["Previsions"]
```

## Lecture du modèle

Comparer les données de gestion aux prévisions. La date de score et le mois d’observation jouent des rôles différents.

Sur 205 incidents, 12 visites par mois permettent d’en repérer 68. Passer à 18 visites mensuelles en repère 94. Vérifier la capacité et le nombre de cas distincts.

Les données sont simulées. Un score élevé aide à prioriser une visite. Il ne remplace pas le diagnostic technique du bâtiment.

## Habilitations

Les rôles restreignent des périmètres de lecture. Pour tester, ouvrir Modélisation, choisir Afficher comme et activer un seul rôle. Vérifier les totaux, le détail, les exclusions et le comportement après effacement. Les comptes et groupes se gèrent dans le service Power BI si le rapport est publié. Les droits de modification du modèle et les appartenances multiples demandent une vérification distincte.

Le fichier transmis peut être inspecté ou modifié par son destinataire. Les données intégrées à cet exercice sont simulées. Un rôle ne protège pas les copies locales des sources.

## Traçabilité

[Indicateurs et formules](Indicateurs.csv) · [Champs](Champs.csv) · [Relations et clés](Relations.csv) · [Permissions de lecture](Habilitations.csv)

La source de référence est le modèle sémantique du projet PBIP. Les exports Power Query et DAX séparés sont des copies pour lecture. Toute mise à jour impose de versionner les entrées, de rapprocher les agrégats et de rejouer la recette.
