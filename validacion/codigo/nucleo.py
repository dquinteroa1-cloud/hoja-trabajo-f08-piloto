"""Núcleo del motor de validación de hojas de trabajo F-08.

Registro de ecuaciones (con fuente y etiqueta), registro de comprobaciones y
criterio de concordancia. Uso personal y de formación.
"""
import math

VERSION_MOTOR = "2026.12.03-1"
# Criterio de concordancia numérica Python vs. hoja: |Δ| <= 1e-9 · max(1, |ref|)
# [criterio adoptado: el mismo de la AutoPrueba V15 (Chk), doble precisión IEEE 754]
TOL_REL = 1e-9

EQ = {}
CHECKS = []
HALLAZGOS = []


def ecuacion(eid, nombre, expr, fuente, etiqueta):
    EQ[eid] = dict(id=eid, nombre=nombre, expr=expr, fuente=fuente, etiqueta=etiqueta)


def concuerda(hoja, py):
    if isinstance(py, str) or isinstance(hoja, str) or py is None or hoja is None:
        return (str(hoja).strip().rstrip('.').upper() == str(py).strip().rstrip('.').upper()), None
    d = hoja - py
    return abs(d) <= TOL_REL * max(1.0, abs(py)), d


def check(ensayo, capa, celda, eid, hoja, py, entradas=None, pasos=None, unidad="", nota=""):
    ok, d = concuerda(hoja, py)
    CHECKS.append(dict(ensayo=ensayo, capa=capa, celda=celda, eq=eid, hoja=hoja, py=py, delta=d,
                       ok=ok, entradas=entradas or {}, pasos=pasos, unidad=unidad, nota=nota))
    return ok


def hallazgo(nivel, ensayo, texto, fuente="", accion=""):
    HALLAZGOS.append(dict(nivel=nivel, ensayo=ensayo, texto=texto, fuente=fuente, accion=accion))


def mean(xs):
    xs = [x for x in xs if isinstance(x, (int, float))]
    return math.fsum(xs) / len(xs)


def rpd(a, b):
    """RPD = |a - b| / ((a + b)/2) — SM 1020 B.12f [norma, fuente por verificar edición]."""
    return abs(a - b) / ((a + b) / 2)


def rango_rel(xs):
    """(máx - mín)/promedio — convención del laboratorio para n >= 2."""
    return (max(xs) - min(xs)) / mean(xs)


def fdil(v):
    """Factor de dilución con la convención de la V14: número >= 1 tal cual, < 1 se invierte,
    texto 'a/b' -> b/a, otro texto -> 1 [criterio de la hoja V14, pendiente de confirmar]."""
    if isinstance(v, (int, float)):
        return 1 / v if v < 1 else v
    s = str(v)
    if "/" in s:
        a, b = s.split("/", 1)
        return float(b) / float(a)
    return 1.0


def red2cs(x):
    """Redondeo a 2 cifras significativas (GUM 7.2.6, PR-16/22 5.4)."""
    if x == 0:
        return 0.0
    return round(x, 1 - int(math.floor(math.log10(abs(x)))))


def red_excel(x, nd):
    """ROUND de Excel (mitad lejos de cero)."""
    from decimal import Decimal, ROUND_HALF_UP
    q = Decimal(1).scaleb(-nd)
    return float(Decimal(repr(x)).quantize(q, rounding=ROUND_HALF_UP))


def fmt(x, nd=6):
    """Número con coma decimal (texto del informe)."""
    if isinstance(x, str) or x is None:
        return str(x)
    if x != 0 and (abs(x) < 1e-3 or abs(x) >= 1e6):
        s = f"{x:.{nd}e}"
        m, e = s.split("e")
        return f"{m.replace('.', ',')}·10^{int(e)}"
    s = f"{x:.{nd}g}" if abs(x) < 1 else f"{x:.{nd}f}".rstrip('0').rstrip('.')
    return s.replace('.', ',')
