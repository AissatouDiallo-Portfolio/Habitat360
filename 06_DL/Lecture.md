# Quelle méthode mérite une place dans la tournée ?

Aissatou Diallo / Habitat360

Les prédictions portent sur une panne collective au cours du mois suivant. Les variables ne contiennent aucune mesure de ce mois cible. Une résidence peut apparaître dans plusieurs exercices. Cette évaluation mesure la prévision temporelle sur un parc connu. Elle ne mesure pas le transfert vers d’autres immeubles.

## Ordre d’évaluation

L’implémentation de référence se trouve dans `05_Python/habitat.py`. `Comparer.py` appelle exactement cette implémentation, réentraîne les modèles et confronte les 5 184 rangs et probabilités du test aux scores livrés. Le tri décroissant est départagé par l’identifiant croissant de la résidence.

1. Les mois cibles antérieurs à 2024 servent à entraîner les modèles.
2. La validation de 2024 classe les candidats selon le nombre de cas observés dans les 12 premiers rangs de chaque mois, puis selon la précision moyenne sur tous les seuils.
3. Les modèles sont réentraînés jusqu’à décembre 2024 et évalués sur 2025. La logistique et le réseau utilisent une normalisation apprise sur le passé. Le réseau possède trois couches cachées de 48, 24 et 12 neurones, avec arrêt anticipé interne à l’apprentissage.
4. Le modèle retenu est réentraîné pour janvier 2026. Ces 144 scores prospectifs sont exclus du test. Aucun résultat de janvier n’est disponible.

| Méthode | Cas repérés sur 205 | Précision | Rappel |
|---|---:|---:|---:|
| Alertes | 68 | 47,22 % | 33,17 % |
| Logistique | 68 | 47,22 % | 33,17 % |
| Gradient | 66 | 45,83 % | 32,20 % |
| Réseau | 66 | 45,83 % | 32,20 % |

À douze visites mensuelles, la logistique et la règle métier repèrent autant de cas. Le réseau a une erreur quadratique des probabilités légèrement inférieure. Ce critère ne mesure pas l’efficacité des douze premiers rangs. Conserver la règle simple comme témoin et examiner les désaccords avec les équipes techniques.

`Capacites.csv` décline 6, 12, 18 et 24 visites, pour le parc et les six agences. Le classement reste commun au parc et les agences ne reçoivent pas chacune un nouveau quota. AP mesure la précision moyenne sur les seuils. Le score de Brier est absent de la règle simple, dont le taux d’alertes ne représente pas une probabilité de panne. `Validation_et_test.csv` conserve les indicateurs de sélection et de test. Les écarts entre agences méritent un suivi mensuel. Les urgences conservent leur propre circuit.
