// Aissatou Diallo / Habitat360
let
    Binaire = Binary.FromText(Text.Combine({"H4sIAAAAAAACA13UK3LDUAxA0b0EB1ifl+R1ISWdgoKyos4UZbL3wPQIei6xjyV93E/vXz/ff7+nt+Nxfj2s/w9BClrSkla0ojWtactXoV1oF9qVdqXdaDfapu3x7X78YR002oQ4oU7IE/qEQKFQrPFLrCKFSiFT6BRChVIhVewxCw6DVqlVjjkag6RVapVapVapVa4xolatUqvUKrVKrVKr1Cr32A2XQ6vSqrQqrWps3Vg7rUqr0qrWWFmrVqVVaVValValVWlVe9wKj4VWrVVr1Vq1Vq1Vjxs1jpRWvcYJs2rVWrVWrVVr1Vq1Vr3H7Twen097rYQK1gUAAA=="}), BinaryEncoding.Base64),
    Copie = Table.FromRecords(Json.Document(Binary.Decompress(Binaire, Compression.GZip))),
    Donnees = Copie,
    Resultat = Table.TransformColumnTypes(Donnees, {{"Valeur", Int64.Type}}, "fr-FR"),
    Cles = {"Valeur"},
    Controle = if Table.RowCount(Resultat) <> 101 or Table.RowCount(Table.Distinct(Resultat, Cles)) <> 101 or List.Contains(List.Combine(Table.ToColumns(Table.SelectColumns(Resultat, Cles))),null) then error "Cout : cardinalité ou clé invalide pour cette édition" else Resultat
in
    Controle
