-- Aissatou Diallo / Habitat360
-- SQLite. Reconstruit uniquement les cinq tables de démonstration.
PRAGMA foreign_keys=ON;
DROP VIEW IF EXISTS v_bilan;
DROP VIEW IF EXISTS v_parc;
DROP VIEW IF EXISTS v_visites;
DROP TABLE IF EXISTS Previsions;
DROP TABLE IF EXISTS Evaluation;
DROP TABLE IF EXISTS Mesures;
DROP TABLE IF EXISTS Gestion;
DROP TABLE IF EXISTS Sites;
CREATE TABLE Sites(Site INTEGER PRIMARY KEY, Residence TEXT NOT NULL, Agence TEXT NOT NULL,
 X INTEGER,Y INTEGER,Parc INTEGER CHECK(Parc>0),AnneeBat INTEGER,DPE TEXT CHECK(DPE IN ('A','B','C','D','E','F','G')),Surface INTEGER,LoyerBase INTEGER);
CREATE TABLE Gestion(Periode INTEGER,Site INTEGER REFERENCES Sites(Site), VacTravaux INTEGER, VacRotation INTEGER,
 Loyer INTEGER,Facture INTEGER,Encaisse INTEGER CHECK(Encaisse BETWEEN 0 AND Facture), Budget INTEGER, Depense INTEGER,
 Demandes INTEGER,Hors48h INTEGER CHECK(Hors48h<=Demandes),Reclamations INTEGER,Panne INTEGER CHECK(Panne IN (0,1)),PRIMARY KEY(Periode,Site)) WITHOUT ROWID;
CREATE TABLE Mesures(Periode INTEGER,Site INTEGER,Releves INTEGER CHECK(Releves>0), Alertes INTEGER,Wh INTEGER,
 PRIMARY KEY(Periode,Site), FOREIGN KEY(Periode,Site) REFERENCES Gestion(Periode,Site)) WITHOUT ROWID;
CREATE TABLE Evaluation(Jeu TEXT,Methode TEXT,AP REAL,AUC REAL,Brier REAL,Visites INTEGER,Incidents INTEGER,
 Detectes INTEGER,Precision12 REAL,Rappel12 REAL,Observations INTEGER,Retenu INTEGER,PRIMARY KEY(Jeu,Methode));
CREATE TABLE Previsions(Site INTEGER REFERENCES Sites(Site),Periode INTEGER,MoisCible INTEGER,Cible INTEGER CHECK(Cible IN(-1,0,1)),Methode TEXT,Score REAL CHECK(Score BETWEEN 0 AND 1),
 Rang INTEGER,PRIMARY KEY(MoisCible,Site), UNIQUE(MoisCible,Rang),FOREIGN KEY(Periode,Site) REFERENCES Gestion(Periode,Site)) WITHOUT ROWID;
CREATE INDEX ix_gestion_site ON Gestion(Site,Periode);
