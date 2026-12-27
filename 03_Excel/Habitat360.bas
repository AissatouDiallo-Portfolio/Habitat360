Attribute VB_Name = "Habitat360"
' Aissatou Diallo / Habitat360
Option Explicit
Public Sub ExporterPilotage()
    Dim feuille As Worksheet, dossier As String, chemin As String
    Set feuille = ThisWorkbook.Worksheets("Pilotage")
    dossier = ThisWorkbook.Path
    If Len(dossier) = 0 Then
        MsgBox "Enregistrez le classeur avant de lancer l'export."
        Exit Sub
    End If
    Application.CalculateFull
    If ThisWorkbook.Worksheets("Simulation").Range("D19").Value <> 0 Or feuille.Range("E25").Value <> 36000 Then
        MsgBox "Verifier les donnees et les controles du parc."
        Exit Sub
    End If
    With feuille.PageSetup
        .PrintArea = "$B$2:$J$30"
        .Orientation = xlLandscape
        .Zoom = False
        .FitToPagesWide = 1
        .FitToPagesTall = 1
        .CenterHorizontally = True
    End With
    chemin = dossier & Application.PathSeparator & "Parc_" & feuille.Range("C5").Value & "_" & Format(Now,"yyyymmdd_hhnnss") & ".pdf"
    If Len(Dir(chemin)) > 0 Then Exit Sub
    feuille.ExportAsFixedFormat Type:=xlTypePDF, Filename:=chemin
    MsgBox "Rapport enregistre dans " & chemin
End Sub
