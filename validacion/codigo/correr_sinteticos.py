"""Corre la capa C (plantillas V14 con datos SINTÉTICOS) y resume la concordancia Python vs. LibreOffice.
Uso: F08_XLSM=/ruta/HojaTrabajo_F08_V14.xlsm python3 correr_sinteticos.py
Criterio de concordancia: |Δ| <= 1e-9·máx(1,|ref|) (nucleo.TOL_REL) [criterio propio de la validación]."""
import collections, nucleo, ecuaciones, capa_c  # noqa: F401  (ecuaciones registra las ecuaciones)

if __name__ == "__main__":
    capa_c.capa_c()
    tot = collections.Counter(); ok = collections.Counter()
    for c in nucleo.CHECKS:
        e = c["ensayo"] if isinstance(c, dict) else c[0]
        tot[e] += 1
        ok[e] += bool(c["ok"] if isinstance(c, dict) else c[-1])
    for e in sorted(tot):
        print(f"{e:15s} {ok[e]}/{tot[e]}")
    print(f"TOTAL {sum(ok.values())}/{sum(tot.values())} · motor {nucleo.VERSION_MOTOR}")
