"""Capa C: plantillas de la macro V14 sin hoja adjunta, con datos SINTÉTICOS, recalculadas en
LibreOffice y comparadas con Python. Todos los valores de entrada de esta capa son SINTÉTICOS."""
import statistics as st
from lo import recalc
from nucleo import check, mean, rpd, fdil, fmt, red_excel, red2cs

def C(ens): return f"C · Macro V14 (datos SINTÉTICOS)"

def acidez_alcalinidad(ens):
    if ens == 'Acidez':
        peq, cel_std, cel_teo, ec_n, ec_c, ec_t = 204.22, 'R23', 'AL21', 'AC_N', 'AC_C', 'AC_TEO'
        std_gL, teo_gL = 4.0844, 0.2042
    else:
        peq, cel_std, cel_teo, ec_n, ec_c, ec_t = 53.0, 'N23', 'AH21', 'AL_N', 'AL_C', 'AL_TEO'
        std_gL, teo_gL = 1.0600, 0.0530
    inp = {cel_std: std_gL, cel_teo: teo_gL, 'J27': 10, 'V27': 19.95, 'J28': 10, 'V28': 20.05,
           'J29': 100, 'V29': 0.10, 'J30': 100, 'V30': 0.12, 'J31': 100, 'V31': 10.10, 'J32': 100, 'V32': 9.85}
    samp = [(100, 4.20), (100, 4.35), (50, 12.40), (50, 12.10), (100, 0.80), (100, 0.95)]
    if ens == 'Alcalinidad': samp += [(25, 30.10), (25, 29.40)]
    for i, (v, t) in enumerate(samp): inp[f'G{40+i}'] = v; inp[f'U{40+i}'] = t
    if ens == 'Acidez': inp['J48'] = 0.0; inp['P48'] = 0.02
    R = recalc(ens, inp)
    Ns = [std_gL * 10 / (peq * v) for v in (19.95, 20.05)]
    for c, n in zip(('AB27', 'AB28'), Ns):
        check(ens, C(ens), c, ec_n, R[c], n, pasos=f"N = ({fmt(std_gL)} × 10) / ({fmt(peq)} × 19,95) = {fmt(n)} eq/L" if c == 'AB27' else None, unidad='N')
    N = mean(Ns); check(ens, C(ens), 'AJ28', 'PROM', R['AJ28'], N, unidad='N')
    teo = teo_gL * 1000 * 50 / peq
    check(ens, C(ens), 'AK22', ec_t, R['AK22'], teo, pasos=f"C_teo = {fmt(teo_gL)} × 1000 × 50 / {fmt(peq)} = {fmt(teo)} mg CaCO3/L", unidad='mg/L')
    ctl = {}
    for r in range(29, 33):
        x = inp[f'V{r}'] * N * 50000 / inp[f'J{r}']; ctl[r] = x
        check(ens, C(ens), f'AB{r}', ec_c, R[f'AB{r}'], x, unidad='mg/L')
    check(ens, C(ens), 'AJ30', 'PROM', R['AJ30'], mean([ctl[29], ctl[30]]), unidad='mg/L')
    check(ens, C(ens), 'AJ32', 'PROM', R['AJ32'], mean([ctl[31], ctl[32]]), unidad='mg/L')
    check(ens, C(ens), 'AJ33', 'REC', R['AJ33'], mean([ctl[31], ctl[32]]) / teo, unidad='fracción',
          pasos=f"%Rec = {fmt(mean([ctl[31], ctl[32]]))} / {fmt(teo)} = {fmt(mean([ctl[31], ctl[32]])/teo*100)} % (la V14 no resta el BM del BFL)")
    xs = {}
    for i, (v, t) in enumerate(samp):
        r = 40 + i
        x = ((t * N) - (0.0 * 0.02 if ens == 'Acidez' else 0)) * 50000 / v; xs[r] = x
        check(ens, C(ens), f'AA{r}', ec_c, R[f'AA{r}'], x, pasos=(f"{ens} = {fmt(t)} × {fmt(N)} × 50 000 / {fmt(v)} = {fmt(x)} mg CaCO3/L" if i == 0 else None), unidad='mg/L')
    for r in range(40, 40 + len(samp), 2):
        p = mean([xs[r], xs[r + 1]])
        if ens == 'Alcalinidad': p = red_excel(p, 1)
        check(ens, C(ens), f'AF{r}', 'PROM', R[f'AF{r}'], p, unidad='mg/L')
        check(ens, C(ens), f'AP{r}', 'RPD', R[f'AP{r}'], rpd(xs[r], xs[r + 1]), unidad='fracción')

def dbo_r():
    ens = 'DBO (R)'
    inp = {'J24': 0.8, 'J25': 1.1, 'J26': 0.9, 'Z24': 'OK', 'AC24': 205.0, 'Z25': 'OK', 'AC25': 199.0, 'Z26': 'OK', 'AC26': 202.0, 'Z27': 'X', 'AC27': 150.0}
    pares = {36: ('250/1000', 'OK', 61.0, 'OK', 63.0), 38: ('100/1000', 'OK', 25.5, 'OK', 26.4),
             40: ('400/1000', 'OK', 40.2, 'X', 10.0), 42: ('164/1000', 'OK', 16.4, 'OK', 16.9)}
    for r, (d, f1, a1, f2, a2) in pares.items():
        inp[f'V{r}'] = d; inp[f'AC{r}'] = f1; inp[f'AE{r}'] = a1; inp[f'AC{r+1}'] = f2; inp[f'AE{r+1}'] = a2
    R = recalc(ens, inp)
    B = mean([0.8, 1.1, 0.9]); check(ens, C(ens), 'N24', 'PROM', R['N24'], B, unidad='mg/L')
    bfl = []
    for r in range(24, 28):
        v = "" if inp[f'Z{r}'] == 'X' else inp[f'AC{r}'] - B
        check(ens, C(ens), f'AG{r}', 'DBOR_C', R[f'AG{r}'] if R[f'AG{r}'] is not None else "", v, unidad='mg/L')
        if v != "": bfl.append(v)
    pb = mean(bfl); check(ens, C(ens), 'AK24', 'PROM', R['AK24'], pb, unidad='mg/L')
    cv = st.stdev(bfl) / pb; check(ens, C(ens), 'AO24', 'CV', R['AO24'], cv, pasos=f"CV = s/x̄ = {fmt(st.stdev(bfl))} / {fmt(pb)} = {fmt(cv*100)} % (≤ 3 %)", unidad='fracción')
    val = {}
    for r, (d, f1, a1, f2, a2) in pares.items():
        F = fdil(d)
        for rr, f, a in ((r, f1, a1), (r + 1, f2, a2)):
            v = "" if f == 'X' else (a - B) * F; val[rr] = v
            check(ens, C(ens), f'AH{rr}', 'DBOR_C', R[f'AH{rr}'] if R[f'AH{rr}'] is not None else "", v,
                  pasos=(f"DBO5 = ({fmt(a)} − {fmt(B)}) × C/D; dilución «250/1000» → C/D = {fmt(F)}; = {fmt(v)} mg/L" if rr == 36 else None), unidad='mg/L')
    u = 0.030329716
    for r in (36, 40):
        vs1 = [val[x] for x in (r, r + 1) if val[x] != ""]; vs2 = [val[x] for x in (r + 2, r + 3) if val[x] != ""]
        p = mean(vs1 + vs2); check(ens, C(ens), f'AK{r}', 'PROM', R[f'AK{r}'], p, unidad='mg/L')
        U = red2cs(2 * u * p); check(ens, C(ens), f'AN{r}', 'U', R[f'AN{r}'], U, pasos=f"U = 2 × {fmt(u)} × {fmt(p)} = {fmt(2*u*p)} → 2 c.s. = {fmt(U)} mg/L" if r == 36 else None, unidad='mg/L')
        q = abs(mean(vs1) - mean(vs2)) / p
        check(ens, C(ens), f'AQ{r}', 'RPD', R[f'AQ{r}'], q, unidad='fracción')

def hg(ens):
    s = ens == 'Hg-s'
    inp = {'F27': 1.0, 'J27': 1000.0, 'O27': 100.0, 'F28': 10.0, 'O28': 100.0, 'F29': 5.0, 'O29': 50.0, 'F30': 2.0, 'O30': 100.0,
           'AG27': 10.0, 'AK27': 9.6, 'AG28': 1.0, 'AK28': 1.05, 'AG29': 0.1, 'AK29': 0.093, 'AG30': 0.002, 'AK30': 0.0021,
           'Z40': 1.0, 'AE40': 0.95}
    if s:
        inp.update({'I34': 1.0, 'L34': 100.0, 'Q34': 0.200, 'U34': 120.0, 'AE34': 590.0, 'I35': 0.5, 'L35': 100.0, 'Q35': 0.250, 'U35': 120.0, 'AE35': 300.0, 'AL69': 0.0454})
        smp = {53: (85.0, 'N.A', 210.0, 198.0), 55: (90.0, 2, 2.0, 2.6), 57: (75.0, '1/5', 950.0, 1010.0)}
        for r, (bs, d, a, b) in smp.items(): inp[f'H{r}'] = bs; inp[f'Q{r}'] = d; inp[f'W{r}'] = a; inp[f'W{r+1}'] = b
    else:
        inp.update({'I34': 50.0, 'L34': 100.0, 'Q34': 0.5, 'U34': 0.4, 'AE34': 1.35, 'I35': 50.0, 'L35': 100.0, 'Q35': 1.0, 'U35': 0.4, 'AE35': 2.30})
        smp = {53: ('N.A', 4.10, 4.40), 55: (10, 0.6, 0.7), 57: ('25/100', 12.0, 12.9)}
        for r, (d, a, b) in smp.items(): inp[f'P{r}'] = d; inp[f'U{r}'] = a; inp[f'U{r+1}'] = b
    R = recalc(ens, inp)
    J = 1000.0; prev = None
    for r in range(27, 31):
        Jr = J if r == 27 else prev
        y = inp[f'F{r}'] * Jr / inp[f'O{r}']; prev = y
        check(ens, C(ens), f'Y{r}', 'HG_CORR', R[f'Y{r}'], y, pasos=f"C = {fmt(inp[f'F{r}'])} × {fmt(Jr)} / {fmt(inp[f'O{r}'])} = {fmt(y)} µg/L" if r == 27 else None)
        check(ens, C(ens), f'AO{r}', 'REC', R[f'AO{r}'], inp[f'AK{r}'] / inp[f'AG{r}'], unidad='fracción')
    for r in (34, 35):
        z = (inp[f'I{r}'] * inp[f'L{r}'] / inp[f'Q{r}']) if s else (inp[f'Q{r}'] * inp[f'L{r}'] / inp[f'I{r}'])
        check(ens, C(ens), f'Z{r}', 'HG_ADS' if s else 'HG_CORR', R[f'Z{r}'], z, pasos=(f"C_ad = {fmt(inp['I34'])} mL × {fmt(inp['L34'])} µg/L / {fmt(inp['Q34'])} g = {fmt(z)} µg/kg" if s and r == 34 else None))
        rec = (inp[f'AE{r}'] - inp[f'U{r}']) / z
        check(ens, C(ens), f'AJ{r}', 'REC_MFL_SM', R[f'AJ{r}'], rec, pasos=f"%Rec = ({fmt(inp[f'AE{r}'])} − {fmt(inp[f'U{r}'])}) / {fmt(z)} = {fmt(rec*100)} %" if r == 34 else None, unidad='fracción')
    check(ens, C(ens), 'AJ40', 'REC', R['AJ40'], 0.95, unidad='fracción')
    ur = 0.0454
    for r, t in smp.items():
        if s:
            bs, d, a, b = t; p = (a + b) / 2
            res = "< LCM" if p < 3 else p * fdil(d) / 1000 * 100 / bs
            check(ens, C(ens), f'AB{r}', 'PROM', R[f'AB{r}'], p)
            check(ens, C(ens), f'AG{r}', 'HG_RES_S', R[f'AG{r}'], res, pasos=(f"Hg = {fmt(p)} × {fmt(fdil(d))} / 1000 × 100 / {fmt(bs)} = {fmt(res)} mg/kg BS" if r == 57 else None), unidad='mg/kg')
            Uc, Rc = 'AL', 'AP'
        else:
            d, a, b = t; p = (a + b) / 2
            res = "< LCM" if p < 1 else p * fdil(d) / 1000
            check(ens, C(ens), f'Z{r}', 'PROM', R[f'Z{r}'], p)
            check(ens, C(ens), f'AE{r}', 'HG_RES_A', R[f'AE{r}'], res, pasos=(f"Hg = {fmt(p)} µg/L × {fmt(fdil(d))} / 1000 = {fmt(res)} mg/L (dilución «25/100» → 100/25 = 4)" if r == 57 else None), unidad='mg/L')
            Uc, Rc = 'AJ', 'AO'
        if res == "< LCM":
            check(ens, C(ens), f'{Uc}{r}', 'U', R[f'{Uc}{r}'], "N.A."); check(ens, C(ens), f'{Rc}{r}', 'RPD', R[f'{Rc}{r}'], "N.A.")
        else:
            check(ens, C(ens), f'{Uc}{r}', 'U', R[f'{Uc}{r}'], red2cs(2 * ur * res))
            check(ens, C(ens), f'{Rc}{r}', 'RPD', R[f'{Rc}{r}'], abs(a - b) / p, unidad='fracción')

def dbo_od():
    ens = 'DBO (OD)'
    inp = {'Q24': 8.6, 'AA24': 8.5, 'Q25': 8.7, 'AA25': 8.55, 'AR63': 0.08}
    cepa = [(5, 8.6, 6.4), (10, 8.6, 4.3), (15, 8.5, 2.0), (20, 8.6, 0.6)]
    for i, (h, n, x) in enumerate(cepa): r = 30 + i; inp[f'H{r}'] = h; inp[f'N{r}'] = n; inp[f'X{r}'] = x
    bfl = [(2, 6, 8.6, 3.9), (2, 6, 8.5, 3.8), (2, 6, 8.6, 4.0), (2, 6, 8.6, 3.7)]
    for i, (g_, j, p, z) in enumerate(bfl): r = 38 + i; inp[f'G{r}'] = g_; inp[f'J{r}'] = j; inp[f'P{r}'] = p; inp[f'Z{r}'] = z
    cols = ['G', 'J', 'M', 'P', 'S', 'V']
    bot = [(10, 2, 8.6, 7.5), (20, 2, 8.6, 6.3), (50, 2, 8.6, 3.2), (100, 2, 8.5, 0.4), (150, 2, 8.5, 0.1), (200, 2, 8.5, 0.0)]
    for c, (al, cp, odi, odf) in zip(cols, bot): inp[f'{c}54'] = al; inp[f'{c}56'] = cp; inp[f'{c}57'] = odi; inp[f'{c}60'] = odf
    R = recalc(ens, inp)
    for c, (q, a) in (('AE24', (8.6, 8.5)), ('AE25', (8.7, 8.55))): check(ens, C(ens), c, 'DBOOD_DOD', R[c], q - a, unidad='mg/L')
    check(ens, C(ens), 'AI24', 'PROM', R['AI24'], mean([0.1, 0.15]), unidad='mg/L')
    S = []; dods = []
    for i, (h, n, x) in enumerate(cepa):
        r = 30 + i; d = n - x; dods.append((d, x)); s_ = d / h; S.append(s_)
        check(ens, C(ens), f'AB{r}', 'DBOOD_DOD', R[f'AB{r}'], d, unidad='mg/L')
        check(ens, C(ens), f'AF{r}', 'DBOOD_S', R[f'AF{r}'], s_, pasos=(f"S = {fmt(d)} / {h} = {fmt(s_)} (mg/L)/mL" if i == 0 else None))
    valid = [s_ for s_, (d, x) in zip(S, dods) if d >= 2 and x >= 1]
    Sm = mean(valid)
    check(ens, C(ens), 'AJ30', 'DBOOD_VAL', R['AJ30'], Sm, pasos=f"Botellas válidas (ΔOD ≥ 2 y OD_f ≥ 1): {len(valid)} de 4 → S̄ = {fmt(Sm)}")
    check(ens, C(ens), 'AN30', 'RANGO', R['AN30'], (max(valid) - min(valid)) / Sm, unidad='fracción')
    for i, (g_, j, p, z) in enumerate(bfl):
        r = 38 + i; d = p - z
        check(ens, C(ens), f'AD{r}', 'DBOOD_DOD', R[f'AD{r}'], d)
        v = (d - Sm * g_) * 300 / j
        check(ens, C(ens), f'AH{r}', 'DBOOD_C', R[f'AH{r}'], v, pasos=(f"DBO5 = ({fmt(d)} − {fmt(Sm)} × {g_}) × 300 / {j} = {fmt(v)} mg/L" if i == 0 else None), unidad='mg/L')
    vals = []
    for c, (al, cp, odi, odf) in zip(cols, bot):
        d = odi - odf; v = (d - Sm * cp) * 300 / al
        check(ens, C(ens), f'{c}61', 'DBOOD_DOD', R[f'{c}61'], d)
        check(ens, C(ens), f'{c}62', 'DBOOD_C', R[f'{c}62'], v, unidad='mg/L')
        if d >= 2 and odf >= 1: vals.append(v)
    p = mean(vals)
    check(ens, C(ens), 'G63', 'DBOOD_VAL', R['G63'], p, pasos=f"Válidas: {len(vals)} → x̄ = {fmt(p)} mg/L", unidad='mg/L')
    check(ens, C(ens), 'G64', 'U', R['G64'], red2cs(2 * 0.08 * p), unidad='mg/L')
    check(ens, C(ens), 'G65', 'RANGO', R['G65'], (max(vals) - min(vals)) / p, unidad='fracción')

def aniones():
    ens = 'Aniones'
    bCl, mCl, bS, mS = 0.012, 0.215, -0.008, 0.162
    inp = {'Q21': bCl, 'X21': mCl, 'Q22': bS, 'X22': mS, 'C28': 5.0, 'O28': 1.090, 'AE28': 1.102, 'C29': 5.0, 'O29': 0.800, 'AE29': 0.815,
           'K66': 10.0, 'Y66': 50.0}
    areas_cl = [3.20, 3.25, 3.18, 3.22, 3.21]; areas_s = [2.40, 2.38, 2.45, 2.41, 2.39]
    for i in range(5): inp[f'J{70+i}'] = areas_cl[i]; inp[f'AF{70+i}'] = areas_s[i]
    R = recalc(ens, inp)
    t = {'T28': (1.090 - bCl) / mCl, 'AJ28': (1.102 - bCl) / mCl, 'T29': (0.800 - bS) / mS, 'AJ29': (0.815 - bS) / mS}
    for k, v in t.items(): check(ens, C(ens), k, 'AN_C', R[k], v, pasos=(f"[E] = (1,090 − {fmt(bCl)}) / {fmt(mCl)} = {fmt(v)} mg/L" if k == 'T28' else None), unidad='mg/L')
    check(ens, C(ens), 'W28', 'REC', R['W28'], t['T28'] / 5, unidad='fracción'); check(ens, C(ens), 'AM29', 'REC', R['AM29'], t['AJ29'] / 5, unidad='fracción')
    check(ens, C(ens), 'AP28', 'RPD', R['AP28'], rpd(t['T28'], t['AJ28']), unidad='fracción')
    FD = 50 / 10; check(ens, C(ens), 'AM66', 'AN_FD', R['AM66'], FD, pasos="FD = 50 / 10 = 5")
    E = [(a - bCl) / mCl for a in areas_cl]; Es = [(a - bS) / mS for a in areas_s]
    for i in range(5):
        check(ens, C(ens), f'O{70+i}', 'AN_C', R[f'O{70+i}'], E[i], unidad='mg/L'); check(ens, C(ens), f'S{70+i}', 'AN_FD', R[f'S{70+i}'], E[i] * FD, unidad='mg/L')
        check(ens, C(ens), f'AK{70+i}', 'AN_C', R[f'AK{70+i}'], Es[i], unidad='mg/L'); check(ens, C(ens), f'AO{70+i}', 'AN_FD', R[f'AO{70+i}'], Es[i] * FD, unidad='mg/L')
    check(ens, C(ens), 'O75', 'PROM', R['O75'], mean(E)); check(ens, C(ens), 'S75', 'PROM', R['S75'], mean(E) * FD)
    check(ens, C(ens), 'O77', 'RPD', R['O77'], rpd(E[0], E[1]), unidad='fracción')

def capa_c():
    acidez_alcalinidad('Acidez'); acidez_alcalinidad('Alcalinidad'); dbo_r(); hg('Hg-a'); hg('Hg-s'); dbo_od(); aniones()

if __name__ == '__main__':
    import nucleo, ecuaciones
    capa_c()
    print(len(nucleo.CHECKS), sum(c['ok'] for c in nucleo.CHECKS))
    for c in nucleo.CHECKS:
        if not c['ok']: print('FALLA', c['ensayo'], c['celda'], repr(c['hoja']), repr(c['py']))
