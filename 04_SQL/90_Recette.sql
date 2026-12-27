-- Aissatou Diallo / Habitat360
-- Rejouer ce SELECT dans SQLite. Les montants sont en euros.
WITH resultat(Indicateur,Observe,Attendu) AS (
    SELECT 'Coût de la vacance', sum(CoutTravaux+CoutRotation), 8989907 FROM v_parc WHERE Annee=2025
    UNION ALL
    SELECT 'Écart au budget', sum(Ecart), 1241290 FROM v_parc WHERE Annee=2025
    UNION ALL
    SELECT 'Écart aux Docks', sum(case when Agence='Les Docks' then Ecart else 0 end), 673049 FROM v_parc WHERE Annee=2025
    UNION ALL
    SELECT 'Solde du programme', round(sum(CoutTravaux)*0.1-150000,2), 340648.30 FROM v_parc WHERE Annee=2025
    UNION ALL
    SELECT 'Égalité locative', sum(abs(Parc*Loyer-CoutTravaux-CoutRotation-Encaisse-Reste)), 0 FROM v_parc WHERE Annee=2025
    UNION ALL
    SELECT 'Cas réels observés', sum(Panne), 205 FROM v_parc WHERE Annee=2025
    UNION ALL
    SELECT '12 visites', (select sum(Cible) from Previsions where Cible>=0 and Rang<=12), 68
    UNION ALL
    SELECT '18 visites', (select sum(Cible) from Previsions where Cible>=0 and Rang<=18), 94
)
SELECT *, ABS(Observe - Attendu) < 0.005 AS Conforme FROM resultat;
