# Deux usages du classeur Excel

Aissatou Diallo / Habitat360

`Habitat360_Sources.xlsx` fournit les tables structurées que Power Query peut lire avec le paramètre `CheminExcel`. Gardez les en-têtes, les noms des tables et la période de référence. Les sources et le modèle embarqué ont été comparés par le script `Concordance.py`.

`Habitat360_Pilotage.xlsx` sert à examiner les résultats et les formules. Ces deux fichiers sont indépendants. Une modification de la source ne met pas à jour toutes les applications.

Pour examiner l’automatisation, lisez le module `Habitat360.bas`. Si vous souhaitez l’exécuter, créez une copie du classeur Pilotage au format `.xlsm`, ouvrez l’éditeur VBA, importez le module et contrôlez la feuille de synthèse avant l’export. Les classeurs livrés en `.xlsx` sont utilisables sans macro. L’exécution des macros sous Excel reste à tester localement.
