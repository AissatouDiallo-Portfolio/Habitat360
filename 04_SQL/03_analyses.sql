-- Aissatou Diallo / Habitat360
-- 1. Occupation et trésorerie avec leurs propres dénominateurs
SELECT * FROM v_bilan ORDER BY Annee;

-- 2. Combien de mois-logements la vacance représente-t-elle ?
SELECT Agence, SUM(VacTravaux) MoisTravaux, SUM(VacRotation) MoisRotation,
 SUM(CoutTravaux) PerteTravauxEUR, SUM(CoutRotation) PerteRotationEUR,
 ROUND(100.0*SUM(Occupes)/NULLIF(SUM(Parc),0),2) OccupationPct
FROM v_parc WHERE Annee=2025 GROUP BY Agence ORDER BY 4 DESC;

-- 3. Reste non encaissé à la fin du mois de facturation (flux)
SELECT Agence,SUM(Reste) NonEncaisse,ROUND(100.*SUM(Reste)/NULLIF(SUM(Facture),0),3) Taux
FROM v_parc WHERE Annee=2025 GROUP BY Agence ORDER BY 3 DESC;

-- 4. Variation à douze mois de l'écart au budget et cumul annuel
WITH m AS (SELECT Periode,Agence,SUM(Ecart) e FROM v_parc GROUP BY 1,2),
q AS (SELECT *, LAG(e,12) OVER(PARTITION BY Agence ORDER BY Periode) AS precedent,
 SUM(e) OVER(PARTITION BY Agence,Periode/100 ORDER BY Periode) AS cumul FROM m)
SELECT * FROM q WHERE Periode>=202501 ORDER BY Agence,Periode;

-- 5. Comparaison énergétique à surface constante dans l'année
SELECT DPE,SUM(Parc)/12 AS Logements, SUM(Wh)/1e9 GWh,
 ROUND(SUM(Wh)*12.0/NULLIF(SUM(Surface),0)/1000,1) KWhM2
FROM v_parc WHERE Annee=2025 GROUP BY DPE;

-- 6. Qualité de service. La cible de 48 h est une hypothèse métier
SELECT Agence,SUM(Demandes) Total,SUM(Reclamations) Reclamations,SUM(Hors48h) Retards,
 ROUND(100.0*SUM(Hors48h)/NULLIF(SUM(Demandes),0),2) PartHorsDelai
FROM v_parc WHERE Annee=2025 GROUP BY Agence ORDER BY PartHorsDelai DESC;

-- 7. Classement témoin sur alertes seules. Le mois source précède le mois cible.
WITH base AS (
 SELECT p.MoisCible,p.Site,p.Cible,p.Rang, ROW_NUMBER() OVER(
 PARTITION BY p.MoisCible ORDER BY 1.0*e.Alertes/e.Releves DESC,p.Site) r
 FROM Previsions p JOIN Mesures e USING(Periode,Site) WHERE p.Cible>=0)
SELECT SUM(Cible) Observes,SUM(Cible*(Rang<=12)) Logistique,SUM(Cible*(r<=12)) AlertesSeules,
 SUM(Cible*(Rang<=12)*(r<=12)) DetectesEnCommun,SUM((Rang<=12)*(r<=12)) ChoixEnCommun FROM base;

-- 8. Capacité de visite et rappel sur 2025. Ne pas confondre les détections et les pannes évitées.
WITH capacite(k) AS(VALUES(6),(12),(18),(24))
SELECT k,k*12 Visites,SUM(Cible*(Rang<=k)) Detectes,ROUND(100.*SUM(Cible*(Rang<=k))/SUM(Cible),2) Rappel
FROM Previsions CROSS JOIN capacite WHERE Cible>=0 GROUP BY k;

-- 9. Programme à examiner au 31 décembre 2025
SELECT * FROM v_visites WHERE MoisCible=202601 ORDER BY Rang;

-- 10. Scénario de remise en location. Les hypothèses restent modifiables
WITH hypotheses(taux,cout) AS(VALUES(0.10,150000))
SELECT ROUND(SUM(CoutTravaux)*taux,0) LoyersPotentiels,ROUND(SUM(CoutTravaux)*taux-cout,0) Solde 
FROM v_parc CROSS JOIN hypotheses WHERE Annee=2025;

-- 11. Contrôle de rapprochement. Le résultat attendu est zéro.
SELECT SUM(ABS(Loyer*Parc-CoutTravaux-CoutRotation-Encaisse-Reste)) AS EcartEUR FROM v_parc;
