// Aissatou Diallo / Habitat360
let
    Binaire = Binary.FromText(Text.Combine({"H4sIAAAAAAACA1XQKw6AQAAD0bugEbT8OQiGIBA4FAmK7N2RdOSovnR7q/W4zueulqbUfyjDGW1Gl9FnDBljxpQxY5QEGASEoBAYgkOACBKBIlgMi/kHLIbFsBgWw2JYDIthaZuyf3iF9rSpAQAA"}), BinaryEncoding.Base64),
    Copie = Table.FromRecords(Json.Document(Binary.Decompress(Binaire, Compression.GZip))),
    Donnees = Copie,
    Resultat = Table.TransformColumnTypes(Donnees, {{"Valeur", Int64.Type}}, "fr-FR"),
    Cles = {"Valeur"},
    Controle = if Table.RowCount(Resultat) <> 31 or Table.RowCount(Table.Distinct(Resultat, Cles)) <> 31 or List.Contains(List.Combine(Table.ToColumns(Table.SelectColumns(Resultat, Cles))),null) then error "Reduction : cardinalité ou clé invalide pour cette édition" else Resultat
in
    Controle
