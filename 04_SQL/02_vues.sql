-- Aissatou Diallo / Habitat360
CREATE VIEW v_parc AS
SELECT g.*,s.Residence,s.Agence,s.Parc,s.DPE,s.Surface,s.X,s.Y,e.Releves,e.Alertes,e.Wh,
 g.Periode/100 AS Annee, g.Periode%100 AS Mois, s.Parc-g.VacTravaux-g.VacRotation AS Occupes,
 g.VacTravaux*g.Loyer AS CoutTravaux,g.VacRotation*g.Loyer AS CoutRotation,
 g.Facture-g.Encaisse AS Reste,g.Depense-g.Budget AS Ecart
FROM Gestion g JOIN Sites s USING(Site) JOIN Mesures e USING(Periode,Site);
CREATE VIEW v_bilan AS
SELECT Annee,ROUND(100.0*SUM(Occupes)/SUM(Parc),3) AS Occupation,
 SUM(CoutTravaux+CoutRotation) AS VacanceEUR, SUM(Facture) Facture, SUM(Encaisse) Encaisse, SUM(Reste) Reste,
 SUM(Budget) Budget, SUM(Depense) Depense, SUM(Hors48h) Hors48h, SUM(Panne) Pannes, SUM(Releves) Releves
FROM v_parc GROUP BY Annee;
CREATE VIEW v_visites AS
SELECT p.MoisCible,p.Rang,p.Site,s.Agence,s.Residence,s.DPE,p.Score,CASE WHEN p.Cible=-1 THEN NULL ELSE p.Cible END AS PanneObservee,
 ROUND(100.0*s.Alertes/s.Releves,2) AS TauxAlerte,s.Demandes,s.Hors48h
FROM Previsions p JOIN v_parc s USING(Site,Periode) WHERE p.Rang<=12;
