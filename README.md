# Hoja de trabajo F-08 automatizada: piloto V14

> **PILOTO, NO VALIDADO EN EXCEL.** Esta versión se verificó con Python y LibreOffice, nunca en Microsoft Excel. No reemplaza a la hoja de trabajo vigente. Úsela **en paralelo** con la hoja oficial y no reporte resultados que salgan solo de esta hoja. Es una herramienta personal y de formación: no es un documento controlado ni habla en nombre de la Fiscalía General de la Nación.

## 1. Qué es

Es un libro de Excel con macro (VBA). En la hoja INICIO se elige el ensayo en la celda C7, y la macro arma la HOJA DE TRABAJO con las fórmulas, protege las celdas calculadas y deja libres las de dato. Las celdas grises son para el dato del analista. Las amarillas también son de dato, pero tienen una fórmula o convención sin confirmar.

- **Descarga del libro:** [`descarga/HojaTrabajo_F08_V14_piloto.xlsm`](descarga/HojaTrabajo_F08_V14_piloto.xlsm) (botón «Download raw file») (SHA-256 `567ba996dbcc0998f21b839b372b5af80f019afe84c837de89a420e336630512`). Verifique el hash antes de usarlo.
- **Instalación y uso:** [INSTRUCTIVO_V14.md](INSTRUCTIVO_V14.md).
- **Cómo reportar fallas:** pestaña *Issues*, con el ensayo, la celda y el valor esperado. Use **solo datos sintéticos**, nunca datos de casos.

## 2. Estado por ensayo

Tabla 1. Estado de las plantillas V14 (2026-12-07)

| Ensayo | Estado en el piloto | Condiciones abiertas |
|---|---|---|
| Acidez, Alcalinidad | Apto para piloto | Corrección de bureta e incertidumbre se ingresan a mano |
| Sólidos | Apto para piloto | El teórico del BFL suma NaCl + celulosa en cualquier tipo de sólido |
| DQO, DQO CC | Apto para piloto | u_rel 5,925 % sin estudio de respaldo; LCM de 150 mg/L fijo; un duplicado < LCM vuelve todo «< LCM»; RPD ≤ 20 % |
| G&A, NK | Apto para piloto | Incertidumbre a mano; la forma de la corrección de bureta en NK es un supuesto |
| Aniones | Apto con reserva | Sin confirmar si el factor de dilución multiplica o divide |
| DBO (OD) | Apto con reserva | u_rel vacía |
| DBO (R) | Apto con reserva | Falta confirmar la definición de B, el RPD ≤ 30 % y la u_rel de 3,033 % |
| Hg-a, Hg-s | Apto con reserva | El bloque MFL necesita 4 filas con promedio; Hg-s tiene la u_rel sin definir (AL69 vacía) y su RPD difiere entre la hoja (≤ 20 %) y la plantilla (±30 %) |
| **Metales** | **NO APTA: no usar** | Faltan el factor F y el bloque MFL/LCM/U, y la plantilla trae 2–3 discos en vez de 9 |

Los criterios de aceptación (recuperación del 80 % al 120 %, RPD, LCM, u_rel) son **criterios del laboratorio**, no requisitos de una norma.

## 3. Defectos conocidos de la macro

1. **Pérdida de datos.** Si cambia el ensayo en C7, la HOJA DE TRABAJO se borra **sin preguntar**. Antes de cambiar el ensayo, guarde una copia (Archivo > Guardar como).
2. La protección no tiene contraseña.
3. Al regenerar varias veces pueden acumularse logos superpuestos (no verificado en Excel).
4. La V14 se guardó con openpyxl, no con Excel. La primera apertura en Excel es parte de la prueba piloto.
5. El encabezado de `macro/modHojaTrabajo.bas` conserva los pasos de instalación de la V06. **No aplican**: la macro ya viene en el .xlsm y no hay que importar nada.
6. La lista de C7 acepta valores escritos a mano que no están en ella. Elija siempre el ensayo de la lista.

## 4. Validación incluida

`validacion/` recalcula en Python, de forma independiente, las fórmulas de las plantillas, usando datos **SINTÉTICOS** recalculados en LibreOffice. Resultado al 2026-12-07: 188 de 188 celdas concordantes (Acidez, Alcalinidad, Aniones, DBO OD, DBO R, Hg-a y Hg-s), con el motor 2026.12.03-1. Los informes PDF de los casos sintéticos de Acidez, Alcalinidad, DBO OD, Aniones y DQO CC están en `validacion/informes_sinteticos/`. DQO CC se validó en otra corrida que no está en este script.

```bash
pip install openpyxl pytest          # y LibreOffice (soffice) en el PATH
cd validacion/codigo
python3 -m pytest -q test_nucleo.py  # pruebas unitarias
F08_XLSM=/ruta/HojaTrabajo_F08_V14.xlsm python3 correr_sinteticos.py
```

**Pendiente para salir del piloto:** repetir los casos en Excel 2019 (ISO/IEC 17025:2017, 7.11.2), corregir los defectos de la sección 3 y obtener la aprobación del laboratorio como documento controlado.

## 5. Reglas del repositorio

- Aquí **no** se suben datos de casos: expedientes, números de OT, códigos de muestra, nombres, cédulas ni resultados reales.
- Los procedimientos (PR-xx) se citan por número. Sus textos no se publican.
- Todo dato de prueba se marca SINTÉTICO.
