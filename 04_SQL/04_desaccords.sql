-- Aissatou Diallo / Habitat360
-- Uniquement des données de test 2025. Une ligne par choix propre à une méthode.
WITH tri AS (
 SELECT p.MoisCible, p.Site, v.Agence, v.Residence, p.Rang AS RangModele,
        ROW_NUMBER() OVER (PARTITION BY p.MoisCible
          ORDER BY 1.0*v.Alertes/v.Releves DESC, p.Site) AS RangAlerte,
        p.Cible AS PanneObservee
 FROM Previsions p
 JOIN v_parc v ON v.Site=p.Site AND v.Periode=p.Periode
 WHERE p.Cible>=0
)
SELECT *, CASE WHEN RangModele<=12 THEN 'Logistique' ELSE 'Alertes' END AS Liste
FROM tri
WHERE (RangModele<=12) <> (RangAlerte<=12)
ORDER BY MoisCible,Liste,Site;
