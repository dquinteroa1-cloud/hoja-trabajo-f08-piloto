Attribute VB_Name = "modPrueba"
Option Explicit

Sub Prueba()
    MsgBox "Las macros SI funcionan en este Excel." & vbCrLf & _
           "Fecha/hora: " & Now() & vbCrLf & _
           "Version de Excel: " & Application.Version, vbInformation, "Prueba de macros - OK"
End Sub
