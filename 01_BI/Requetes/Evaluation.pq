// Aissatou Diallo / Habitat360
let
    Binaire = Binary.FromText(Text.Combine({"H4sIAAAAAAACA8XSwU7cMBAG4HfxOUIz47FnvDfaShWoUIQKl4rDdtdqLaGEJtleqr47k1C0CZHYpZfap4ydib/4//rbneedW7nb9X3ZrvvS1K5yF7n/0WyzlT8130vXl5+7bOXTK7eCEx+UVLy355v3Q0ExaBDEyr1rS26HEohqYoyVuy1d6XPnVshcubN6U7a57odnsdUPuc+bcTlC5a7avLHtTY00NLH3hyGVu14/POT7p6pnSMOs3OdvXW5/jWce+5HaTmtYmwf/VAdkH9v1tthR9i4W9JJ07wJJHpHmrkAsx7M4LVgGIBHROYtE+TALDrIu865tavv0MwtDDArDX/zLiiQQhOOUlSgk9G+4LooLFyoEG3HuQhYhm0e7vuSuPxRBZrWW0wh6DhBApiZlZiT/iokgzCKoywgKjeNFBD0KiKejI7gwLcLHhCFginuRxQxG4lRkGU3yBtHyljioH8YLEWEKSPTvt7TIHZMHiYATkcTo41zkNQDTfxTdPQKqA3pIAgUAAA=="}), BinaryEncoding.Base64),
    Copie = Table.FromRecords(Json.Document(Binary.Decompress(Binaire, Compression.GZip))),
    Donnees = if CheminExcel = null or Text.Trim(CheminExcel) = "" then Copie else Excel.Workbook(File.Contents(CheminExcel),null,true){[Item="H_Evaluation",Kind="Table"]}[Data],
    Resultat = Table.TransformColumnTypes(Donnees, {{"Jeu", type text}, {"Methode", type text}, {"AP", type number}, {"AUC", type number}, {"Brier", type number}, {"Visites", Int64.Type}, {"Incidents", Int64.Type}, {"Detectes", Int64.Type}, {"Precision12", type number}, {"Rappel12", type number}, {"Observations", Int64.Type}, {"Retenu", Int64.Type}}, "fr-FR"),
    Cles = {"Jeu","Methode"},
    Controle = if Table.RowCount(Resultat) <> 6 or Table.RowCount(Table.Distinct(Resultat, Cles)) <> 6 or List.Contains(List.Combine(Table.ToColumns(Table.SelectColumns(Resultat, Cles))),null) then error "Evaluation : cardinalité ou clé invalide pour cette édition" else Resultat
in
    Controle
