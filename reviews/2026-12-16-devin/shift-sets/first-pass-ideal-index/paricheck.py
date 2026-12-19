"""Independent cross-check via PARI/GP (cypari2): absolute norm and ideal norm."""
import cypari2
pari = cypari2.Pari()
pari.allocatemem(2 * 10 ** 9, silent=True) if hasattr(pari, 'allocatemem') else None
_nf = {}


def nf(N):
    if N not in _nf:
        _nf[N] = pari(f'nfinit(x^{N}+1)')
    return _nf[N]


def pol(h):
    return pari('+'.join(f'({c})*x^{i}' for i, c in enumerate(h)) or '0')


def pari_index(f, g):
    N = len(f)
    K = nf(N)
    I = pari.idealadd(K, pol(f), pol(g))
    return int(pari.idealnorm(K, I))


def pari_norm(h):
    N = len(h)
    return abs(int(pari.norm(pari.Mod(pol(h), pari(f'x^{N}+1')))))
