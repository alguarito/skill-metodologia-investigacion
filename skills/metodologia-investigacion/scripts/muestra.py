#!/usr/bin/env python3
"""Tamaños de muestra orientativos (aproximación normal, dos colas)."""
import argparse, math
from statistics import NormalDist

def z(p): return NormalDist().inv_cdf(p)

def proporcion(N, error, confianza, p, deff=1):
    # primero el efecto de diseño y después la población finita
    n0 = z(1 - (1 - confianza) / 2) ** 2 * p * (1 - p) / error ** 2 * deff
    return math.ceil(n0 if N is None else n0 / (1 + (n0 - 1) / N))

def correlacion(r, alfa, potencia):
    return math.ceil(((z(1 - alfa / 2) + z(potencia)) / math.atanh(abs(r))) ** 2 + 3)

def grupos(d, alfa, potencia, deff=1):
    a = z(1 - alfa / 2)
    return math.ceil((2 * ((a + z(potencia)) / abs(d)) ** 2 + a * a / 4) * deff)

def detectable(n, alfa, potencia, deff=1):
    a = z(1 - alfa / 2); util = n / deff - a * a / 4
    return (a + z(potencia)) * math.sqrt(2 / util) if util > 1 else None

def numero(s):
    try: v = float(s.replace(",", "."))
    except ValueError: raise argparse.ArgumentTypeError("debe ser un número")
    if not math.isfinite(v): raise argparse.ArgumentTypeError("debe ser un número finito")
    return v

def frac(s):
    v = numero(s)
    if not 0 < v < 1: raise argparse.ArgumentTypeError("debe estar entre 0 y 1")
    return v

def magnitud(s):
    v = abs(numero(s))
    if v == 0: raise argparse.ArgumentTypeError("debe ser distinto de 0")
    return v

def coef(s):
    v = magnitud(s)
    if v >= 1: raise argparse.ArgumentTypeError("debe estar entre -1 y 1, sin incluirlos")
    return v

def entero(s):
    v = int(s)
    if v < 1: raise argparse.ArgumentTypeError("debe ser 1 o más")
    return v

def main():
    P = argparse.ArgumentParser(description=__doc__)
    S = P.add_subparsers(dest="modo", required=True)
    q = S.add_parser("proporcion", help="estimar una proporción (aleatorio simple)")
    q.add_argument("--poblacion", type=entero); q.add_argument("--error", type=frac, default=.05)
    q.add_argument("--confianza", type=frac, default=.95); q.add_argument("--p", type=frac, default=.5)
    for m, a, h in (("correlacion", "--r", "correlación mínima de interés"), ("grupos", "--d", "d de Cohen mínima de interés")):
        q = S.add_parser(m); q.add_argument(a, type=coef if a == "--r" else magnitud, required=a == "--r", help=h)
        q.add_argument("--alfa", type=frac, default=.05); q.add_argument("--potencia", type=frac, default=.8)
    S.choices["grupos"].add_argument("--n", type=entero, help="casos por grupo ya fijos: calcula el d detectable")
    for m in ("proporcion", "grupos"):
        S.choices[m].add_argument("--conglomerado", type=entero, default=1, help="casos por curso o lugar")
        S.choices[m].add_argument("--icc", type=numero, default=0.0, help="parecido dentro del curso, de 0 a 1")
    for q in S.choices.values(): q.add_argument("--perdida", type=numero, default=0.0, help="pérdida prevista, de 0 a 0,9")
    a = P.parse_args()
    if not 0 <= a.perdida <= .9: P.error("--perdida va de 0 a 0.9")
    deff = 1
    if a.modo != "correlacion":
        if not 0 <= a.icc <= 1: P.error("--icc va de 0 a 1")
        if (a.icc > 0) != (a.conglomerado > 1): P.error("--icc y --conglomerado se usan juntos")
        deff = 1 + (a.conglomerado - 1) * a.icc
    if a.modo == "grupos":
        if (a.d is None) == (a.n is None): P.error("grupos pide --d o --n, uno de los dos")
        if a.n:
            if a.perdida: a.n = math.floor(a.n * (1 - a.perdida))
            d = detectable(a.n, a.alfa, a.potencia, deff)
            if d is None: P.error("muy pocos casos para calcular")
            print(f"Con {a.n} casos completos por grupo se detecta d = {d:.2f} o mayor (alfa {a.alfa}, potencia {a.potencia}, efecto de diseño {deff:.2f})")
            if a.conglomerado > 1 and a.n < 2 * a.conglomerado: print("Con un solo curso por grupo, programa y curso se confunden: el cálculo no lo resuelve.")
            return
    if a.modo == "proporcion":
        n = proporcion(a.poblacion, a.error, a.confianza, a.p, deff)
        nota = f"error {a.error}, confianza {a.confianza}, p {a.p}, N {a.poblacion or 'no indicada'}, efecto de diseño {deff:.2f}"
        que = "casos"
    elif a.modo == "correlacion":
        n = correlacion(a.r, a.alfa, a.potencia); que = "casos"; nota = f"r {a.r}, alfa {a.alfa}, potencia {a.potencia}"
    else:
        n = grupos(a.d, a.alfa, a.potencia, deff); que = "casos por grupo"; nota = f"d {a.d}, alfa {a.alfa}, potencia {a.potencia}, efecto de diseño {deff:.2f}; grupos independientes e iguales"
    print(f"{n} {que} con datos completos ({nota})")
    if deff > 1: print(f"{math.ceil(n / a.conglomerado)} cursos completos de {a.conglomerado}" + (" por grupo; con pocos cursos el cálculo se queda corto" if a.modo == "grupos" else ""))
    if a.perdida: print(f"{math.ceil(n / (1 - a.perdida))} {que} por invitar, con pérdida de {a.perdida:.0%}")
    print("Aproximación; confirmar en un programa de potencia si el resultado es ajustado.")

if __name__ == "__main__": main()
