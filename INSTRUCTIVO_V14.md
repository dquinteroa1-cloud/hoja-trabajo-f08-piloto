# Instructivo de uso: hoja de trabajo F-08 automatizada V14 (piloto)

> **PILOTO, NO VALIDADO EN EXCEL.** Úselo en paralelo con la hoja vigente. No es un documento controlado ni habla en nombre de la Fiscalía General de la Nación.

**Requisito:** Excel de escritorio para Windows. No sirven Excel Online, la app móvil ni LibreOffice, porque en ellos la macro no corre o corre distinto. Mac no está probado.

## 1. Instalación (una sola vez por computador)

1. En la página del repositorio, abra la carpeta `descarga/`, haga clic en `HojaTrabajo_F08_V14_piloto.xlsm` y use el botón «Download raw file». Para verificar el hash en Windows: `certutil -hashfile HojaTrabajo_F08_V14_piloto.xlsm SHA256` debe dar el SHA-256 del README.
2. Guárdelo en una carpeta local, por ejemplo `Documentos\Laboratorio\`, y no en OneDrive ni en una carpeta de red.
3. **Desbloquee el archivo.** Clic derecho sobre el archivo > Propiedades. Si abajo aparece la casilla «Desbloquear», márquela y dé Aceptar. Sin este paso, Excel puede bloquear la macro porque el archivo viene de internet.
4. Abra el archivo con Excel. Si aparece la barra amarilla, haga clic en «Habilitar edición» y luego en «Habilitar contenido».
5. Si las macros siguen sin correr, revise Archivo > Opciones > Centro de confianza > Configuración de macros: debe estar en «Deshabilitar macros con notificación». Otra opción es agregar la carpeta como *ubicación de confianza*. Si el equipo lo administra TI y no lo permite, repórtelo como Issue.

La V14 **ya trae la macro incluida**: no hay que importar el .bas. Los archivos de `macro/` son el código fuente, para revisarlo.

## 2. Uso

1. En la hoja **INICIO**, elija el ensayo en la celda **C7**. La HOJA DE TRABAJO se genera sola.
2. Diligencie solo las celdas grises y amarillas. Las demás están protegidas y se calculan solas.
3. Lea el comentario de cada celda (triángulo rojo): ahí está el numeral del procedimiento o la etiqueta SUPUESTO.
4. **Antes de cambiar de ensayo, guarde una copia con otro nombre.** Cambiar C7 borra la hoja sin preguntar.
5. No use Metales.

## 3. Si «no pasa nada» al cambiar C7

1. Haga la prueba mínima: abra `macro/Prueba_Macros.xlsx`, importe `macro/modPrueba.bas` (Alt+F11 > Archivo > Importar) y siga las instrucciones de la hoja. Si allí tampoco corren las macros, el problema es de configuración de su Excel y no del libro.
2. Alt+F11 > busque el módulo `modHojaTrabajo`, ponga el cursor dentro de `Diagnostico` y pulse F5. El mensaje dice si falta alguna hoja o plantilla.

## 4. Qué reportar en el piloto

Abra un Issue por cada hallazgo con: versión de Excel, ensayo, celda, datos de entrada **sintéticos**, valor obtenido y valor esperado.
