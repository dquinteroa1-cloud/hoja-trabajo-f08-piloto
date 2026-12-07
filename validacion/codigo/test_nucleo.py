"""Pruebas unitarias del núcleo (python3 -m pytest o python3 test_nucleo.py)."""
import math
from nucleo import rpd, rango_rel, fdil, red2cs, red_excel, concuerda

def test_rpd():
    assert math.isclose(rpd(10, 12), 2 / 11)
def test_rango():
    assert math.isclose(rango_rel([1, 2, 3]), 1.0)
def test_fdil():
    assert fdil(2) == 2 and fdil(0.5) == 2 and fdil('25/100') == 4 and fdil('N.A') == 1
def test_redondeo():
    assert red2cs(103.97) == 100 and red2cs(0.538909) == 0.54 and red_excel(2.345, 2) == 2.35
def test_concordancia():
    assert concuerda(1.0 + 5e-10, 1.0)[0] and not concuerda(1.0 + 5e-9, 1.0)[0] and concuerda('< LCM', '< lcm')[0]
def test_grubbs_critico_n4():
    # t de Student con nu = 2 tiene cuantil cerrado: t = (2p-1)/sqrt(2p(1-p))
    n, a = 4, 0.05
    p = 1 - a / (2 * n); t = (2 * p - 1) / math.sqrt(2 * p * (1 - p))
    G = (n - 1) / math.sqrt(n) * math.sqrt(t * t / (n - 2 + t * t))
    assert abs(G - 1.4812) < 1e-4   # ISO 5725-2, n = 4, 5 %

if __name__ == '__main__':
    for k, f in list(globals().items()):
        if k.startswith('test_'): f(); print('OK', k)
