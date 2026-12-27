// Aissatou Diallo / Habitat360
let
    Binaire = Binary.FromText(Text.Combine({"H4sIAAAAAAACA5XSvUoDURDF8Ve53DrIzp2ZfHXpFezFYk1W2BB3JYlpxAfKM1jmxYxg4dFZ2FPegT/nFr+H93zf7Nt+0+RlqUqpZJJXXdf8PCf5rm8PeXm93rZPzW53vedK0rbuTjf5Y/K3LmFdoC7p+XI+7aNcw1wh1/RS7w9BbGFsEFuq42UPY4fYr8tt0E7DdgrtNG3f2i6IZ2E8g3j2He+ib8/Deg71PNX95fMY1IuwXkC9SIfm9RhsSxVLqX7nUqV+HdYDzgCaSOr6yJnEzgSgSUmby3n9P1dErhxyReRKIldErhRyReRKIVdErgxyReRKIVdErhxyReTKIVdErhxyReTKIVcZcDYKuUrsbCRyQ+TGITdEbiRyQ+RGITdEbhRyQ+TGIDdEbhRyQ+TGITdEbhxyQ+TGITdEbhxykwFno5CbxM5GIndE7hxyR+ROIndE7hRyR+ROIXdE7gxyR+ROIXdE7hxyR+TOIXdE7hxyR+TOIXcZcDYKuUvsbAj54xfD3CPllQsAAA=="}), BinaryEncoding.Base64),
    Copie = Table.FromRecords(Json.Document(Binary.Decompress(Binaire, Compression.GZip))),
    Donnees = if CheminExcel = null or Text.Trim(CheminExcel) = "" then Copie else Excel.Workbook(File.Contents(CheminExcel),null,true){[Item="H_Calendrier",Kind="Table"]}[Data],
    Resultat = Table.TransformColumnTypes(Donnees, {{"Periode", Int64.Type}, {"Annee", Int64.Type}, {"Mois", Int64.Type}, {"Libelle", type text}}, "fr-FR"),
    Cles = {"Periode"},
    Controle = if Table.RowCount(Resultat) <> 48 or Table.RowCount(Table.Distinct(Resultat, Cles)) <> 48 or List.Contains(List.Combine(Table.ToColumns(Table.SelectColumns(Resultat, Cles))),null) then error "Calendrier : cardinalité ou clé invalide pour cette édition" else Resultat,
    Ref = Table.SelectRows(Controle, each [Periode] = [Annee] * 100 + [Mois] and [Annee] >= 2022 and [Annee] <= 2025 and [Mois] >= 1 and [Mois] <= 12),
    Base = if Table.RowCount(Ref) <> 48 then error "Calendrier incomplet" else Ref,
    Liste = Table.AddColumn(Base, "Date", each let d = #date([Annee], [Mois], 1) in List.Dates(d, Date.DaysInMonth(d), #duration(1, 0, 0, 0))),
    Jours = Table.TransformColumnTypes(Table.ExpandListColumn(Liste, "Date"), {{"Date", type date}}),
    Trimestre = Table.AddColumn(Jours, "Trimestre", each "T" & Text.From(Date.QuarterOfYear([Date])), type text),
    Etiquette = Table.AddColumn(Trimestre, "MoisCourt", each Date.ToText([Date], "MMM", "fr-FR"), type text)
in
    Etiquette
