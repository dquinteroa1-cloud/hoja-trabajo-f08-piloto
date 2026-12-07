"""Registro de ecuaciones con su fuente. Números entre corchetes = referencias IEEE del informe."""
from nucleo import ecuacion as E

N, L, S, P, V = "[norma verificada]", "[criterio del laboratorio]", "[supuesto]", "[práctica común]", "[no verificado]"

# ---- Generales
E("PROM", "Promedio de réplicas", "x̄ = (x1 + x2 + … + xn)/n", "Estadística elemental; SM 1020 B [4]", P)
E("RPD", "Diferencia porcentual relativa (2 réplicas)", "RPD = |x1 − x2| / ((x1 + x2)/2) × 100",
  "SM 1020 B (QC, duplicados) [4] [fuente por verificar: numeral 12f]; el criterio (≤ 20 % o ≤ 30 %) lo fija el F-08 de cada ensayo [9]", L)
E("RANGO", "Rango relativo (máx − mín)/promedio", "RPD* = (máx − mín) / x̄ × 100",
  "Convención del laboratorio (F-08 DQO, AL29) [9]; para 2 réplicas equivale a RPD", L)
E("U", "Incertidumbre expandida con u_rel fija", "U = k · u_rel · resultado , k = 2 (resultado en la unidad que se reporta; en Hg-s, base seca)",
  "GUM 6.2 [2] para U = k·u_c; u_rel constante sin estudio de validación documentado", V)
E("REC", "Recuperación del BFL", "%Rec = C_medida / C_teórica × 100",
  "SM 1020 B [4] (convención QC); criterio del F-08 [9]: 80–120 % (en Hg, 90–110 % para el BFL inicial)", L)
E("REC_MFL_SM", "Recuperación de la MFL (forma SM)", "%Rec = (C_fortificada − C_matriz) / C_adicionada × 100",
  "SM 1020 B [4] [fuente por verificar: numeral 12e]", "[fuente por verificar]")
E("REC_MFL_ADJ", "Recuperación de la MFL (forma usada en las hojas adjuntas)", "%Rec = C_fortificada / (C_matriz + C_adicionada) × 100",
  "Práctica de las hojas adjuntas; no coincide con SM 1020 B [4]", L)
E("LCM", "Decisión < LCM", "Si x̄ < LCM → «< LCM» (sin U ni RPD)", "Criterio del laboratorio [9][11]; significado de LCM por confirmar", V)
E("PESO_CTE", "Control de peso constante", "Δ = |m2 − m1| ≤ 0,5 mg",
  "SM 2540 B/C/D [4]: repetir hasta un cambio < 4 % de la pesada anterior o 0,5 mg, lo que sea menor [fuente por verificar: edición]; SM 5520 [4] [no verificado]; PR-01/PR-19 [8]", L)

# ---- DQO
E("DQO_BM", "Promedio absorbancia del blanco de método", "Ā_BM = promedio(A_BM,i)", "PR-11 Anexo 1 [8]", L)
E("DQO_C", "DQO por curva", "C = ((A − Ā_BM) − b)/m × f_dil",
  "ISO 15705:2002 [3]; SM 5220 D [4]; PR-11 §5.3 [8] (la resta del BM y la forma de la curva son del PR-11)", N)
E("DQO_LCM_ADJ", "Regla LCM (hoja adjunta)", "Si promedio(C1, C2) < 150 mg/L → «< LCM»", "F-08 DQO adjunta (AC29) [9]; LCM 150 mg/L", V)
E("DQO_LCM_V14", "Regla LCM (macro V14)", "Si mín(C1, C2)/f_dil < 150 mg/L → «< LCM»", "Macro V14 (AH37) [12]; LCM 150 mg/L", V)
E("DQO_MADRE", "DQO de la solución madre (KHP)", "DQO_madre = m_KHP(mg) × 1,176 × 1000 / V(mL)",
  "SM 5220 B/D (1,176 mg O2/mg KHP) [4]; PR-11 Reactivos [8]", N)
E("DQO_CCORR", "Concentración corregida del patrón", "C_corr = C_teórica × DQO_madre / 10 000", "PR-11 Reactivos y Anexo 1 [8]", L)
E("DQO_REG", "Regresión lineal de la curva", "m = Σ(x−x̄)(y−ȳ)/Σ(x−x̄)²; b = ȳ − m·x̄; r = Pearson",
  "Mínimos cuadrados ordinarios; SM 1020 B [4]; ISO 8466-1 [14]", N)
E("DQO_RECALC", "Recálculo de cada patrón", "e = ((Ā − b)/m − C_corr)/C_corr", "SM 1020 B / 5220 D [4] [fuente por verificar: ±5 %]", L)

# ---- G&A
E("GA_RES", "Residuo extraído", "R = P3 − P2", "PR-19 §5.3 [8]; SM 5520 D [4]", N)
E("GA_C", "Grasas y aceites", "G&A = 1000 · R(mg) / V(mL)", "SM 5520 D [4]; PR-19 §5.3 [8]", N)
E("GA_CBM", "G&A corregida por el blanco", "G&A_neta = G&A − G&A_BM", "PR-19 §5.3 [8] (restar BM)", L)
E("GA_STOCK", "Solución de referencia (ácido esteárico + hexadecano)", "c = (m_est + m_hex)/V_acetona; m_ad = c · V_alícuota",
  "SM 5520 (material de referencia) [4]; preparación del laboratorio", L)
E("GA_TEO", "G&A teórica del BFL", "G&A_teo = 1000 · m_ad(mg) / V(mL)", "Conversión de unidades", P)

# ---- NK
E("NK_N", "Normalidad del H2SO4 (estandarización con Na2CO3)", "N = (A · B)/(53 · C)",
  "SM 2310/2320/4500-NH3 (Na2CO3, peso equivalente 53,00) [4]; PR-21 §5.3 fórmula 1 [8]", N)
E("NK_C", "Nitrógeno Kjeldahl", "NK = (A − B) · N · 14 · 1000 / V",
  "SM 4500-Norg B y 4500-NH3 C [4] (equivale a (A−B)·280/V con N = 0,02); PR-21 §5.3 fórmula 2 [8]", N)
E("NK_CBM", "NK menos BM (concentración)", "NK_neta = NK − NK_BM", "Hoja adjunta; SM resta volúmenes (A − B) [4]", L)
E("GRUBBS", "Prueba de Grubbs (un valor)", "G = máx|x_i − x̄|/s ; G_crít(n, α)", "ISO 5725-2:2019 §7.3.4 [5] [fuente por verificar: tabla 5]", N)

# ---- Sólidos
E("SOL_C", "Sólidos", "S = 1000 · (A − B)/V ; A = última masa constante (mg), B = masa 0 (mg), V (mL)",
  "SM 2540 B/C/D [4]; PR-01 §5.x.3 [8]", N)
E("SOL_TEO", "Concentración teórica del BFL de sólidos", "S_teo = 1000 · m_patrón(mg)/V(mL); SST: celulosa; SDT: NaCl; STT: ambos",
  "SM 2540 [4] por analogía; PR-01 [8] no la escribe", S)

# ---- Acidez / Alcalinidad
E("AC_N", "Normalidad NaOH (KHP)", "N = (A · B)/(204,22 · C)", "SM 2310 B [4]; PR-02 §5.3.1 [8]", N)
E("AC_C", "Acidez", "Acidez = [(A·B) − (C·D)] · 50 000 / V", "SM 2310 B [4]; PR-02 §5.3.2 [8]", N)
E("AC_TEO", "Acidez teórica del BFL (KHP)", "C_teo = g/L · 1000 · 50 / 204,22", "Estequiometría KHP → CaCO3; PR-02 §5.3.3 [8]", N)
E("AL_N", "Normalidad ácido (Na2CO3)", "N = (A · B)/(53 · C)", "SM 2320 B [4]; PR-14 §5.3.1 [8]", N)
E("AL_C", "Alcalinidad", "Alc = A · N · 50 000 / V", "SM 2320 B [4]; PR-14 §5.3.2 [8]", N)
E("AL_TEO", "Alcalinidad teórica del BFL (Na2CO3)", "C_teo = g/L · 1000 · 50 / 53", "Estequiometría Na2CO3 → CaCO3; PR-14 §5.3.3 [8]", N)

# ---- DBO
E("DBOR_C", "DBO5 respirométrica", "DBO5 = (A − B̄_BM) · C/D", "PR-16 §5.3 [8] (definición de B cortada en el PDF fuente); SM 5210 D [4]", V)
E("CV", "Coeficiente de variación", "CV = s/x̄", "SM 5210 D [4]; PR-16 §5.7 criterio ≤ 3 % [8]", L)
E("DBOOD_DOD", "Consumo de OD", "ΔOD = OD_i − OD_f", "SM 5210 B [4]; PR-22 §5.3 [8]", N)
E("DBOOD_S", "Factor de la cepa", "S = ΔOD_cepa / V_cepa", "SM 5210 B [4]; PR-22 §5.3 [8]", N)
E("DBOOD_C", "DBO5 con cepa", "DBO5 = (ΔOD − S · V_cepa) · 300 / V_muestra", "SM 5210 B [4]; PR-22 §5.3 [8]", N)
E("DBOOD_VAL", "Validez de botella", "Válida si ΔOD ≥ 2,0 mg/L y OD_f ≥ 1,0 mg/L", "SM 5210 B [4]; PR-22 [8]", N)

# ---- Hg
E("HG_CORR", "Concentración corregida del estándar", "C = V_std · C_std / V_final", "Dilución (C1V1 = C2V2); práctica del laboratorio [8]", P)
E("HG_ADS", "Concentración adicionada (suelo)", "C_ad (µg/kg) = V(mL) · C(µg/L) / m(g)", "Conversión de unidades", P)
E("HG_RES_A", "Hg en agua", "Hg (mg/L) = x̄(µg/L) · f_dil / 1000 ; < LCM si x̄ < 1 µg/L", "EPA 7473 [7]; PR-15 [8]; LCM del laboratorio", L)
E("HG_RES_S", "Hg en suelo, base seca", "Hg (mg/kg) = x̄(µg/kg) · f_dil / 1000 · 100 / %BS ; < LCM si x̄ < 3", "EPA 7473 [7]; PR-15/PR-09 [8] (base seca no escrita)", S)

# ---- Aniones
E("AN_C", "Concentración por curva (cromatografía iónica)", "[E] = (Área − b)/m", "SM 4110 B [4]; PR-20 §5.3 [8]", N)
E("AN_FD", "Factor de dilución", "FD = V_final / V_alícuota ; [D] = [E] · FD", "PR-20 §5.3 [8] (convención por confirmar)", S)
