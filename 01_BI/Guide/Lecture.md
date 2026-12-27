# Habitat360 | Guide de lecture du modèle

Aissatou Diallo / Habitat360

## Prise en main

Ouvrez le projet `Aissatou_Diallo_H3.pbip` avec son dossier de rapport et son dossier de modèle. Le paramètre facultatif `CheminExcel` vide conserve les copies JSON compressées dans les requêtes. Pour relire les tables de gestion depuis Excel, renseignez le chemin absolu local du classeur `Habitat360_Sources.xlsx` et actualisez. Rétablissez le paramètre vide avant diffusion.

L’édition cible les 48 mois de janvier 2022 à décembre 2025. Power Query contrôle les volumes, les clés, les types, les périodes et certaines bornes métier. Les tables de paramètres et le détail comparatif des trois modèles restent embarqués. Le changement de source sert à relire le même contrat de données. Changer de période ou de modèle demanderait aussi une mise à jour des contrôles et des instantanés.

## Navigation

Une agence sélectionnée dans la synthèse ouvre **Fiche agence** par le menu d’extraction. Dans **Vacance**, le graphique de droite propose de descendre des agences aux résidences.

Le survol du graphique de synthèse appelle une infobulle dédiée. Utilisez **Ctrl + clic** sur les boutons en mode édition. Chaque page conserve ses segments. Le signet **Réinitialiser** rétablit les valeurs de départ de la page. Le bouton **Retour** de la fiche restitue le contexte précédent. Les images, vidéos et la démonstration web montrent la version web de cette même étude. Le rapport PBIP privilégie les graphiques natifs, l’extraction et les segments.

## Périodes et cardinalités

`Calendrier` étend les 48 mois en 1 461 dates civiles continues. La hiérarchie descend de l’année au trimestre et au mois. Les faits sont mensuels et pointent sur le premier jour. Ne pas interpréter la date comme un suivi quotidien. Les comparaisons N−1 demandent une seule année. La première année ne dispose d’aucun historique antérieur. Pour comparer des plages partielles, sélectionnez des mois contigus.

Les relations vont du côté unique des dimensions vers le côté multiple des faits. Les paramètres de scénario n’ont volontairement pas de relation physique. ## Patrimoine, test et décisions

`Mensuel` contient une ligne par résidence et par mois. `Sites` porte le parc, la surface et la classification énergétique. La table contient aussi la photographie du classement de janvier 2026, sans résultat observé. Les mesures d’occupation comptent des logements-mois pour éviter de sommer des taux.

Les loyers théoriques sont répartis entre mois vacants pour travaux, vacance entre baux, encaissements et factures restant ouvertes. Un contrôle comptable isole l’écart de rapprochement. Le coût du programme de remise en location est unique au niveau retenu. Il est déduit une seule fois du supplément de facturation potentiel. Ne pas additionner les soldes de simulations effectuées séparément par agence.

`Previsions` couvre les 1 728 cibles observées du modèle logistique. `Comparatif` ajoute les 5 184 scores des trois méthodes. Chaque table est filtrée par la résidence et le calendrier. La date active est le mois cible. La relation inactive rattache le mois de production du score au calendrier pour la mesure `Scores à date`. Par exemple, janvier 2025 a été préparé en décembre 2024. Les 12 cohortes cibles de 2025 correspondent à 11 mois de production en 2025, soit 1 584 scores.

Les visites sont classées sur tout le parc avant filtrage. Le paramètre de capacité change les visites retenues. Les agences voient uniquement les visites qui les concernent. Les scores de janvier 2026 n’entrent jamais dans les taux de détection du test 2025. La table historique globale `Evaluation` reste masquée et ses lignes sont bloquées par chaque rôle local. Les visuels comparent les modèles à partir du détail filtrable `Comparatif`.


## Accès et gouvernance

La colonne de sécurité est `Sites[Agence]`. Dans **Modélisation**, choisir **Afficher comme** et sélectionner un seul rôle à la fois. Comparer les résultats du rapport avec `17_Tests/Attendus_RLS.csv`. Tester aussi une extraction, la fiche de détail et le retour à la vue globale.

Le rôle `Agence_Les_Docks` doit montrer un dépassement de 673 049 € en 2025. Contrôlez la disparition des cinq autres agences sur les résidences, les mois, les scores et les visites proposées. Les rangs globaux peuvent rester discontinus après filtrage.

Les filtres RLS sont définis dans le modèle. Les affectations d’utilisateurs et la diffusion contrôlée relèvent du service Power BI. Les rôles cumulés peuvent étendre le périmètre. La distribution du projet source, des données et du fichier modifiable ne constitue pas un contrôle d’accès. Réserver ces livrables à l’étude de données simulées.

## Pièces de référence

Le fichier `Schema_initial.pdf` décrit le modèle de départ. La structure actuelle est celle du fichier `model.bim` et du présent guide. Les requêtes du dossier `Requetes` sont des copies lisibles des partitions. `DAX/Catalogue.dax` rassemble les définitions pour revue. Seules les requêtes `Verification.dax` et `Perimetres.dax` sont destinées à une exécution directe dans la vue Requête DAX.
