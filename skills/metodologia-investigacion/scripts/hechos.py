#!/usr/bin/env python3
"""Busca posibles choques entre lo que una tesis dice de un mismo hecho en lugares distintos.

Uso: python3 -I hechos.py documento.md            lista corta de posibles choques (empezar aquí)
     python3 -I hechos.py documento.md --tema fechas --tema permisos     todas las menciones de esos temas
     python3 -I hechos.py documento.md --extra "huerta escolar|taller 5"     un término propio del trabajo
     python3 -I hechos.py documento.md --resumen     cuántas menciones hay por tema
Lee texto o Markdown (un .docx se convierte antes con pandoc). No juzga:
muchos choques tendrán explicación. Comparar es tarea de quien audita.
"""
import argparse, re, sys
from pathlib import Path

NUM = r"(?:\d+(?:[.,]\d+)?|un[ao]?|dos|tres|cuatro|cinco|seis|siete|ocho|nueve|diez|once|doce|trece|catorce|quince|veint\w+|treinta|cuarenta|cincuenta)"
MES = r"(?:enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|octubre|noviembre|diciembre)"
def cuenta(cosas): return rf"\b{NUM}\s+(?:\w+\s+){{0,3}}(?:{cosas})"

TEMAS = {
 "propósito": r"tiene (?:por|como) (?:objetivo|objeto|propósito|finalidad)|objetivo general|(?:el|su) (?:objetivo|propósito|fin) (?:fue|es|era)|est[ae] (?:tesis|estudio|trabajo|investigación|artículo) (?:\w+ )?(?:estudia|analiza|examina|evalúa|diseña|busca|presenta)|se propone|busca (?:comprender|analizar|evaluar|determinar|diseñar|describir|interpretar|establecer|identificar)|buscó|pretende|el propósito",
 "sesiones y etapas": cuenta(r"sesi[oó]n(?:es)?|talleres|encuentros|ciclos?|fases?|etapas?|semanas|meses|visitas|recorridos"),
 "asistencia": r"asisti(?:ó|eron)|asistencia|asistentes|ausent\w+|inasisten\w+",
 "participantes y casos": cuenta(r"estudiantes|niñ[oa]s|participantes|docentes|familias|personas|casos|informantes|grupos|cursos|sabedores|directivos"),
 "piezas y registros": cuenta(r"entrevistas|encuestas|cuestionarios|producciones|textos|diarios|registros|observaciones|documentos|fuentes|estudios|artículos|antecedentes|citas|códigos|audios"),
 "jueces y validación": r"juece?s?\b|juicio de expertos|validaci[oó]n (?:de|por)|validad[oa]s?\b|V de Aiken|expertos",
 "pilotaje y ajustes": r"pilot\w+|ajust(?:e|es|ó|ada|ado|adas|ados|aron)\b|reformul\w+|modificaci\w+|versi[oó]n (?:final|definitiva|validada|ajustada)",
 "instrumentos y confiabilidad": cuenta(r"ítems?|preguntas|criterios|indicadores|dimensiones|categor[ií]as|instrumentos|ejes|niveles") + r"|alfa de cronbach|omega de|confiabilidad",
 "registro y transcripción": r"transcri\w+|íntegr\w+|literalmente|interrump\w+|se grab\w+|grabaci\w+|no se registr\w+|sin registro|incomplet\w+|se perdi\w+",
 "programas e IA": r"inteligencia artificial|\bIA\b|ChatGPT|Gemini|Claude|Copilot|Atlas\.?ti|NVivo|MAXQDA|SPSS|Jamovi|WhatsApp|Google \w+|Drive|Canva|\bWatson\b",
 "permisos": r"consentimiento|asentimiento|autorizaci[oó]n(?:es)?\b|comité|aval\b|an[oó]nim\w+|confidencial\w+",
 "fechas": rf"\b\d{{1,2}}(?:\.º)?\s+(?:de\s+)?{MES}|\b{MES}\s+\d{{1,2}}\b|\b(?:entre|de|desde|en|hasta)\s+{MES}\b|\b\d{{1,2}}/\d{{1,2}}/\d{{2,4}}\b|\b\d{{1,2}}-\d{{1,2}}-\d{{4}}\b",
 "verbos en futuro": r"\bse\s+\w+(?:ará|erá|irá|arán|erán|irán)\b|\b(?:permitirá|buscará|incluirá|realizará|aplicará|participarán|contará)n?\b",
 "límites y absolutos": r"\btod[oa]s l[oa]s\b|\bning[uú]n\w*\b|\bsiempre\b|\bnunca\b|limitaci\w+|no fue posible|no se pudo|no alcanz\w+",
}

VALOR = {p: str(i) for i, p in enumerate("cero uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciséis diecisiete dieciocho diecinueve veinte veintiuno veintidós veintitrés veinticuatro veinticinco veintiséis veintisiete veintiocho veintinueve treinta".split())}
VALOR.update({"cuarenta": "40", "cincuenta": "50", "sesenta": "60"})
N = r"(?:\d{1,3}(?:\.\d{3})+|\d+(?:,\d+)?|" + "|".join(sorted((k for k in VALOR if k not in ("cero", "uno")), key=len, reverse=True)) + ")"
COSAS = {
 "sesiones": r"sesi[oó]n(?:es)?", "talleres": r"talleres", "módulos": r"m[oó]dulos", "encuentros": r"encuentros", "ciclos": r"ciclos", "fases": r"fases", "etapas": r"etapas", "semanas": r"semanas", "meses": r"meses", "horas": r"horas", "minutos": r"minutos",
 "estudiantes": r"estudiantes|niñ[oa]s|alumn[oa]s|jóvenes", "participantes": r"participantes|encuestad[oa]s|entrevistad[oa]s|informantes", "familias": r"familias|acudientes|padres", "docentes": r"docentes|maestr[oa]s|profesor[ae]s", "expertos": r"jueces|expertos|validadores", "grupos": r"grupos|cursos",
 "entrevistas": r"entrevistas", "encuestas": r"encuestas|cuestionarios|respuestas", "producciones": r"producciones|cuadernos|textos|cuentos", "documentos": r"documentos|fuentes|estudios|artículos|antecedentes|investigaciones", "instrumentos": r"instrumentos",
 "ítems": r"ítems?|preguntas|reactivos", "criterios": r"criterios|indicadores", "categorías": r"categor[ií]as|dimensiones|ejes", "códigos": r"códigos", "objetivos": r"objetivos", "hipótesis": r"hipótesis|supuestos", "equipos": r"equipos|computadores|dispositivos",
}
TOTAL = r"íntegr(?:o|a|os|as|amente)\b|por completo|en su totalidad|sin (?:ajustes|modificaciones|cambios|excepci[oó]n|pérdidas)|no requiri(?:ó|eron)|no fue necesario|\btod[oa]s l[oa]s (?:estudiantes|niñ[oa]s|participantes|sesiones|entrevistas|familias|instrumentos|ítems|docentes|grupos|registros|actividades)|\bning[uú]n[oa]?\b (?:estudiante|participante|ajuste|cambio|dato|caso|sesi[oó]n)|an[oó]nim[oa]s?|validad[oa]s? antes|antes del trabajo de campo"
SALVO = r"cancel(?:ó|aron|ad[oa]s?)\b|después de (?:la|las) (?:prueba|pruebas|aplicaci[oó]n|encuesta|entrevistas?)|interrump(?:e|en|i[oó]|ieron)\b|incomplet[oa]s?|no se registr\w+|sin registro|no asisti\w+|ausent\w+|se perdi\w+|se retir\w+|no respondi\w+|excepto|salvo|versi[oó]n ajustada|(?:se|fue|fueron) (?:ajust|modific|reformul|corrig)\w+|recomend(?:ó|aron)|faltan? |vací[oa]s?\b|excluid[oa]s?|parcial(?:es|mente)?|nombres? y apellidos?|correo"

def norma(s): return re.sub(r"[\wáéíóúñ]+(?:,\d+)?", lambda m: VALOR.get(m[0].lower(), m[0]), s)

def leer(lineas):
    ap = "inicio"
    for i, l in enumerate(lineas, 1):
        m = re.match(r"#{1,6}\s+(.*\S)", l)
        if m: ap = re.sub(r"[\[\]{}*]|\(#.*?\)|\.anchor|#_\w+", "", m[1]).strip()[:32] or ap
        if "](#" in l and re.search(r"\d+\]\(#", l): continue  # tabla de contenido
        if re.match(r"(?:\d[\d.]*\s*)?(?:referencias|bibliograf)", ap, re.I): continue
        yield i, ap, re.sub(r"\s+", " ", l)

def choques(lineas, ancho):
    texto = list(leer(lineas)); cif = {c: {} for c in COSAS}; asis = []; bloques = {"a": [], "b": []}
    rango = rf"(?:entre\s+(?:las\s+|los\s+)?)?{N}\s*(?:y|a|-|–|o)\s*{N}(?:\s+de\s+(?:los|las)\s+{N})?|{N}\s+de\s+(?:los|las)\s+{N}|{N}"
    pats = {c: re.compile(rf"(?<![\w.,])({rango})\s+(?:(?!de\b|y\b|a\b|con\b|en\b)\w+\s+){{0,1}}(?:{p})\b", re.I) for c, p in COSAS.items()}
    pa = re.compile(rf"(asisti\w+|asistencia|asisten|participaron|respondieron|completaron|matriculad\w+)([^.;]{{0,60}}?)(?<![\w.,])({rango})(?![\w%])", re.I)
    for i, ap, l in texto:
        for c, r in pats.items():
            for m in r.finditer(l):
                v = re.sub(r"\b(?:entre|los|las)\s+", "", norma(m[1]).lower()).strip()
                cif[c].setdefault(v, []).append(f"L{i}")
        for m in pa.finditer(l): asis.append((i, ap, l[max(0, m.start() - 50):m.end() + 40].strip()))
        for k, p in (("a", TOTAL), ("b", SALVO)):
            for m in re.finditer(p, l, re.I): bloques[k].append((i, ap, l[max(0, m.start() - ancho):m.end() + ancho].strip(" |+-=")))
    print("# Posibles choques. Cada fila se resuelve: coincide, se explica o no coincide.\n\n## 1. Una misma cosa con cifras distintas (cifra: líneas)")
    for c, d in cif.items():
        if len(d) > 1: print(f"- **{c}:** " + "; ".join(f"{v}: {', '.join(dict.fromkeys(ls[:5]))}{'…' if len(ls) > 5 else ''}" for v, ls in sorted(d.items(), key=lambda x: -len(x[1]))))
    print("\n## 2. Cuántos asistieron, participaron o respondieron")
    vistos = set()
    for i, ap, x in asis:
        if x not in vistos: vistos.add(x); print(f"L{i} [{ap}] {x}")
    for k, t in (("a", "3a. Afirmaciones totales (comparar una por una con 3b)"), ("b", "3b. Excepciones, faltas y ajustes")):
        print(f"\n## {t}"); vistos = set(); fin = {}
        for i, ap, x in bloques[k]:
            if x[:60] in vistos or fin.get(i, 0) >= 3: continue
            vistos.add(x[:60]); fin[i] = fin.get(i, 0) + 1; print(f"L{i} [{ap}] …{x}…")
    print("\n## 4. Duraciones (la misma cosa, ¿dura lo mismo?)")
    dur = {}
    for i, ap, l in texto:
        for m in re.finditer(rf"\b(?:un|una|{N})\s+(?:semestres?|trimestres?|bimestres?|años?(?:\s+(?:escolar|lectivo|académico)(?:es)?)?|mes(?:es)?|semanas?|per[ií]odos?)\b(?!\s+(?:de edad|atrás))", l, re.I): dur.setdefault(norma(m[0]).lower(), []).append(f"L{i}")
    print("; ".join(f"{k}: {', '.join(dict.fromkeys(v[:6]))}{'…' if len(v) > 6 else ''}" for k, v in dur.items()) or "ninguna")
    for t, p in (("5. Umbrales y criterios de decisión", rf"(?:igual o (?:superior|mayor|menor|inferior)|superior(?:es)? a|inferior(?:es)? a|mayor(?:es)? (?:a|que|de)|menor(?:es)? (?:a|que|de)|m[ií]nimo de|al menos|como m[ií]nimo|[<>≥≤=])\s*(?:a\s+|del?\s+|el\s+|al\s+)?(?:0?[.,]\d+|{N})(?:\s*%)?|{N}\s*%\s*o más"), ("6. Fechas (ordenarlas y comparar)", TEMAS["fechas"])):
        print(f"\n## {t}"); vistos = set()
        for i, ap, l in texto:
            for m in re.finditer(p, l, re.I):
                x = l[max(0, m.start() - 55):m.end() + 25].strip(" |+-=")
                if x[-40:] not in vistos: vistos.add(x[-40:]); print(f"L{i} …{x}…")
    print("\n## 7. Varios autores con verbo en singular")
    M = r"[A-ZÁÉÍÓÚÑ][\w'’-]+"; hay = False
    for i, ap, l in texto:
        for m in re.finditer(rf"(?:{M} (?:y|e|&) {M}|{M} et al\.),? \(\d{{4}}[a-z]?\),? (?:\w+[óé]|\w+(?:ea|iene|one|ice|ala|ina|ula|era|enta|ica|uye|erva|uestra))\b", l): hay = True; print(f"L{i} …{l[max(0, m.start() - 30):m.end() + 20]}…")
    if not hay: print("ninguno")
    print("\nFalta revisar por tema: propósito, permisos, verbos en futuro, programas e IA (--tema).")

def sin(t): return t.lower().translate(str.maketrans("áéíóú", "aeiou"))

def main():
    P = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    P.add_argument("archivo"); P.add_argument("--tema", action="append", type=lambda t: next((k for k in TEMAS if sin(k) == sin(t)), None) or P.error("temas: " + "; ".join(TEMAS)), help="se puede repetir; vale sin tildes")
    P.add_argument("--extra", help="expresión propia del trabajo, por ejemplo un concepto o un código")
    P.add_argument("--ancho", type=int, default=90, help="caracteres a cada lado")
    P.add_argument("--resumen", action="store_true", help="solo cuántas menciones hay por tema")
    a = P.parse_args()
    f = Path(a.archivo)
    if f.suffix.lower() in (".docx", ".pdf", ".doc", ".odt"): sys.exit("Convierta primero el archivo a texto o Markdown.")
    try: lineas = f.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeDecodeError) as e: sys.exit(f"No se pudo leer: {e}")
    if not (a.tema or a.extra or a.resumen): return choques(lineas, min(a.ancho, 70))
    temas = {t: TEMAS[t] for t in (a.tema or ([] if a.extra else TEMAS))}
    if a.extra:
        try: re.compile(a.extra)
        except re.error as e: sys.exit(f"--extra no es válida: {e}")
        temas["extra"] = a.extra
    for tema, patron in temas.items():
        r = re.compile(patron, re.I); apartado = "inicio"; filas = []; vistos = set()
        for i, l in enumerate(lineas, 1):
            m = re.match(r"#{1,6}\s+(.*\S)", l)
            if m: apartado = re.sub(r"[\[\]{}*]|\(#.*?\)|\.anchor|#_\w+", "", m[1]).strip()[:60] or apartado
            if "](#" in l and re.search(r"\d+\]\(#", l): continue
            l = re.sub(r"\s+", " ", l); fin = -1
            for m in r.finditer(l):
                if m.start() < fin: continue
                x, y = max(0, m.start() - a.ancho), min(len(l), m.end() + a.ancho); fin = y
                trozo = l[x:y].strip(" |+-=")
                if trozo in vistos: continue
                vistos.add(trozo); filas.append(f"L{i} [{apartado}] …{trozo}…")
        print(f"\n## {tema}: {len(filas)}")
        if not a.resumen: print("\n".join(filas))

if __name__ == "__main__": main()
