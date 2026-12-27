// Aissatou Diallo / Habitat360
let
    Binaire = Binary.FromText(Text.Combine({"H4sIAAAAAAACA4uuVgrLLM4sSS1WslIwq9VRQOYbGqELWKAJGJnUxgIAQddvCUMAAAA="}), BinaryEncoding.Base64),
    Copie = Table.FromRecords(Json.Document(Binary.Decompress(Binaire, Compression.GZip))),
    Donnees = Copie,
    Resultat = Table.TransformColumnTypes(Donnees, {{"Visites", Int64.Type}}, "fr-FR"),
    Cles = {"Visites"},
    Controle = if Table.RowCount(Resultat) <> 4 or Table.RowCount(Table.Distinct(Resultat, Cles)) <> 4 or List.Contains(List.Combine(Table.ToColumns(Table.SelectColumns(Resultat, Cles))),null) then error "Capacite : cardinalité ou clé invalide pour cette édition" else Resultat
in
    Controle
