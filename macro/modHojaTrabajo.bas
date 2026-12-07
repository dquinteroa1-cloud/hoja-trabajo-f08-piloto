Attribute VB_Name = "modHojaTrabajo"
Option Explicit

' =====================================================================
' FGN-MS02-02-F-08 - Hoja de Trabajo Automatizada
' Laboratorio Grupo Analisis Ambientales - Fiscalia General de la Nacion
'
' INSTALACION: ver INSTALACION_Y_USO.md
'   1. Abrir el archivo .xlsm en Excel de escritorio (no Excel Online).
'   2. Alt+F11 para abrir el Editor de VBA.
'   3. Archivo > Importar archivo... > seleccionar este modHojaTrabajo.bas
'   4. Volver a Excel, ir a la hoja INICIO.
'   5. Insertar > Formas > (elegir un rectangulo), dibujarlo, clic derecho
'      sobre la forma > Asignar macro... > GenerarHojaTrabajo > Aceptar.
'   6. Guardar el archivo como .xlsm (Excel habilitado para macros).
' =====================================================================

Sub GenerarHojaTrabajo()
    ' Punto de entrada del boton "GENERAR" en la hoja INICIO.
    RegenerarHoja
End Sub

Sub RegenerarHoja()
    Dim ensayo As String
    Dim srcName As String
    Dim wsSrc As Worksheet
    Dim wsDest As Worksheet
    Dim col As Long, rw As Long

    On Error GoTo ErrHandler

    ensayo = Trim(ThisWorkbook.Sheets("INICIO").Range("C7").Value)
    If ensayo = "" Then
        MsgBox "Seleccione un ensayo en la lista desplegable (celda C7) antes de generar.", vbExclamation, "Falta seleccion"
        Exit Sub
    End If

    srcName = "PLANT_" & ensayo
    Set wsSrc = Nothing
    On Error Resume Next
    Set wsSrc = ThisWorkbook.Sheets(srcName)
    On Error GoTo ErrHandler

    If wsSrc Is Nothing Then
        MsgBox "No se encontro la plantilla '" & srcName & "'. Verifique el nombre del ensayo en INICIO!C7.", vbCritical, "Plantilla no encontrada"
        Exit Sub
    End If

    Set wsDest = ThisWorkbook.Sheets("HOJA DE TRABAJO")

    Application.ScreenUpdating = False
    Application.DisplayAlerts = False

    ' Descongelar destino y limpiar todo su contenido/formato previo
    On Error Resume Next
    wsDest.Unprotect
    On Error GoTo ErrHandler
    wsDest.Cells.Clear

    ' Hacer visible temporalmente la plantilla de origen para poder copiarla
    Dim prevState As XlSheetVisibility
    prevState = wsSrc.Visible
    wsSrc.Visible = xlSheetVisible

    wsSrc.Cells.Copy
    wsDest.Cells(1, 1).PasteSpecial Paste:=xlPasteAll
    Application.CutCopyMode = False

    ' Copiar anchos de columna y alturas de fila
    For col = 1 To 100
        wsDest.Columns(col).ColumnWidth = wsSrc.Columns(col).ColumnWidth
    Next col
    For rw = 1 To 120
        wsDest.Rows(rw).RowHeight = wsSrc.Rows(rw).RowHeight
    Next rw

    wsDest.Tab.Color = wsSrc.Tab.Color

    ' Volver a ocultar la plantilla de origen
    wsSrc.Visible = prevState

    ProtegerHoja wsDest

    wsDest.Activate
    wsDest.Range("A1").Select

    Application.ScreenUpdating = True
    Application.DisplayAlerts = True

    MsgBox "Hoja de trabajo generada para el ensayo: " & ensayo, vbInformation, "Listo"
    Exit Sub

ErrHandler:
    Application.ScreenUpdating = True
    Application.DisplayAlerts = True
    MsgBox "Error al generar la hoja de trabajo: " & Err.Number & " - " & Err.Description, vbCritical, "Error"
End Sub

Sub ProtegerHoja(ws As Worksheet)
    ' Protege la hoja manteniendo editables solo las celdas ya marcadas
    ' como desbloqueadas (relleno gris/amarillo) en la plantilla original.
    On Error Resume Next
    ws.Protect DrawingObjects:=True, Contents:=True, Scenarios:=True, _
        AllowFormattingCells:=False, AllowFormattingColumns:=False, AllowFormattingRows:=False
    On Error GoTo 0
End Sub

Sub MarcarCeldas()
    ' Utilidad de mantenimiento: re-aplica el relleno gris a todas las
    ' celdas desbloqueadas de la hoja activa (util si se edita una plantilla
    ' manualmente y se pierde el formato visual de "celda a diligenciar").
    Dim ws As Worksheet
    Dim c As Range
    Set ws = ActiveSheet
    For Each c In ws.UsedRange
        If Not c.Locked Then
            If c.Interior.ColorIndex = xlNone Then
                c.Interior.Color = RGB(217, 217, 217)
            End If
        End If
    Next c
    MsgBox "Celdas de entrada resaltadas en: " & ws.Name, vbInformation
End Sub

Sub MostrarPlantillas()
    ' Muestra todas las hojas PLANT_* para inspeccion/edicion manual.
    Dim ws As Worksheet
    For Each ws In ThisWorkbook.Worksheets
        If Left(ws.Name, 6) = "PLANT_" Then
            ws.Visible = xlSheetVisible
        End If
    Next ws
    MsgBox "Plantillas visibles. Recuerde ejecutar OcultarPlantillas antes de cerrar/compartir el archivo.", vbInformation
End Sub

Sub OcultarPlantillas()
    ' Vuelve a ocultar (veryHidden) todas las hojas PLANT_*.
    Dim ws As Worksheet
    For Each ws In ThisWorkbook.Worksheets
        If Left(ws.Name, 6) = "PLANT_" Then
            ws.Visible = xlSheetVeryHidden
        End If
    Next ws
    MsgBox "Plantillas ocultas nuevamente.", vbInformation
End Sub

Sub Diagnostico()
    ' Diagnostico rapido: confirma que el proyecto VBA se importo bien y
    ' que el libro tiene la estructura esperada. Ejecutar con F5 dentro del
    ' editor VBA (o asignar a un boton) si "no pasa nada" al pulsar GENERAR.
    Dim msg As String
    Dim ws As Worksheet
    Dim countPlant As Integer

    msg = "=== DIAGNOSTICO modHojaTrabajo ===" & vbCrLf
    msg = msg & "Libro: " & ThisWorkbook.Name & vbCrLf
    msg = msg & "Ruta: " & ThisWorkbook.FullName & vbCrLf
    msg = msg & "Macros habilitadas: SI (si ve este mensaje, la macro SI se ejecuto)" & vbCrLf & vbCrLf

    On Error Resume Next
    msg = msg & "Hoja INICIO existe: " & (Not ThisWorkbook.Sheets("INICIO") Is Nothing) & vbCrLf
    msg = msg & "Hoja HOJA DE TRABAJO existe: " & (Not ThisWorkbook.Sheets("HOJA DE TRABAJO") Is Nothing) & vbCrLf
    On Error GoTo 0

    countPlant = 0
    For Each ws In ThisWorkbook.Worksheets
        If Left(ws.Name, 6) = "PLANT_" Then countPlant = countPlant + 1
    Next ws
    msg = msg & "Plantillas PLANT_ encontradas: " & countPlant & vbCrLf

    On Error Resume Next
    msg = msg & "Ensayo seleccionado (INICIO!C7): " & ThisWorkbook.Sheets("INICIO").Range("C7").Value & vbCrLf
    On Error GoTo 0

    MsgBox msg, vbInformation, "Diagnostico"
End Sub
