# Du classement à la décision

Aissatou Diallo / Habitat360

## Ce qui est utilisable localement

Ouvrir Visites.html. Les douze propositions de janvier sont incluses dans la page. Le responsable vérifie les bons de travaux et choisit un statut. Une visite prévue exige une date en janvier. Un report demande un motif. Il faut exporter le CSV pour disposer d’une copie durable. Le stockage local dépend des réglages du navigateur.

Le programme alertes.py relit la base en lecture seule et produit trois CSV. Le premier contient le mois demandé, le second les agences dont le dépassement excède 5 % du budget 2025 et le troisième les désaccords de 2025. Le mois par défaut est 202601. Pour un mois historique, exécuter par exemple « python 05_Python/Automatisation/alertes.py 202503 ». Le programme remplace les extractions de même nom. Il n’actualise pas le fichier HTML. Conserver les décisions dans un fichier distinct. Tournee.csv donne le détail technique de janvier avec un score entre 0 et 1.

## Proposition pour une équipe Microsoft 365

Les éléments ci-dessous sont des spécifications de mise en œuvre. Aucune application ni aucun flux cloud n’a été déployé.

1. Importer les lignes de Visites_202601.csv dans une liste de test nommée Visites. Délimiteur point-virgule, nombres avec point décimal. Définir Cle comme texte unique, par exemple 202601-88. Prévoir Rang et Site en entier, ScorePct et AlertesPct en décimal sur 100, Residence, Agence, DPE et Statut en texte. Ajouter DatePrevue en date, Motif en texte et conserver l’historique de version.
2. Configurer un flux Power Automate déclenché au dépôt d’un classeur validé dans le dossier de test. Pour l’exemple, importer le CSV dans une table Excel nommée Propositions. Lister ses lignes, vérifier les douze rangs uniques puis rechercher chaque Cle dans Visites. Ajouter les nouvelles propositions avec le statut initial « A valider ». Garder les dates et motifs déjà saisis en cas de réimport. En cas de clé dupliquée, bloquer ce lot pour contrôle. Aucune notification n’est nécessaire pour la démonstration.
3. Dans une application canevas, ajouter la source Visites et une galerie. Une sélection par agence côté interface ne remplace pas les droits d’accès sur la liste. Utiliser une source de test distincte pour l’essai.

## Exemples Power Fx pour une configuration française

Galerie des lignes restant à vérifier, avec le nom technique Rang.

~~~powerfx
SortByColumns(Filter(Visites; Statut = "A valider"); "Rang"; SortOrder.Ascending)
~~~

Pour un bouton placé dans la galerie, avec un sélecteur de date nommé Jour et une zone de texte classique nommée Commentaire, la formule suivante constitue un point de départ à adapter et tester dans un environnement dédié.

~~~powerfx
If(
    IsBlank(Jour.SelectedDate) || Text(Jour.SelectedDate; "yyyymm") <> Left(ThisItem.Cle; 6);
    Notify("Choisir une date du mois prévu"; NotificationType.Warning);
    Patch(Visites; ThisItem; {Statut: "Prévue"; DatePrevue: Jour.SelectedDate; Motif: Commentaire.Text})
)
~~~

Tester la réimportation du même lot, un changement de statut simultané, un mois sans aucun résultat et une date hors période. Les pannes observées sont renseignées séparément après clôture. Les techniciens gardent la responsabilité des interventions.

## Variante de calcul avec Spark

Générer les partitions du dossier lac. Dans un environnement Spark équipé de PySpark, exécuter la fonction agreger du module traitement_spark.py avec la session, le dossier parent des années et un dossier de sortie neuf. Dans Fabric, fournir les chemins accessibles à la session. L’écriture est conditionnée à la concordance des quatre totaux de contrôle. Le calcul local testé utilise PyArrow. Cette variante Spark reste à qualifier avec l’infrastructure retenue.
