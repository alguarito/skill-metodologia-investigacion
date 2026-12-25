"""Pruebas de los scripts del skill. Uso: python3 -m unittest discover -s tests"""
import json, re, subprocess, sys, unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SKILL = RAIZ / "skills" / "metodologia-investigacion"


def correr(script, *args):
    return subprocess.run([sys.executable, "-X", "utf8", str(SKILL / "scripts" / script), *map(str, args)],
                          capture_output=True, text=True, encoding="utf-8")


class Muestra(unittest.TestCase):
    def primera(self, *args):
        r = correr("muestra.py", *args)
        self.assertEqual(r.returncode, 0, r.stderr)
        return int(r.stdout.split()[0])

    def test_valores_conocidos(self):
        self.assertEqual(self.primera("grupos", "--d", 0.5), 64)
        self.assertEqual(self.primera("grupos", "--d", 0.8), 26)
        self.assertEqual(self.primera("proporcion"), 385)
        self.assertEqual(self.primera("proporcion", "--poblacion", 600), 235)
        self.assertEqual(self.primera("correlacion", "--r", 0.3), 85)

    def test_rechaza_entradas_invalidas(self):
        for args in (("grupos",), ("grupos", "--d", 0), ("correlacion", "--r", 1),
                     ("proporcion", "--error", 5), ("grupos", "--d", 0.5, "--icc", 0.1)):
            self.assertNotEqual(correr("muestra.py", *args).returncode, 0, args)


class Hechos(unittest.TestCase):
    ejemplo = RAIZ / "ejemplos" / "estudio-ficticio.md"

    def test_encuentra_los_choques_del_ejemplo(self):
        r = correr("hechos.py", self.ejemplo)
        self.assertEqual(r.returncode, 0, r.stderr)
        for esperado in ("**sesiones:** 8", "**estudiantes:** 64", "un semestre", "10 semanas", "García y Pérez (2015) plantea",
                         "Cinco familias entregaron"):
            self.assertIn(esperado, r.stdout)

    def test_tema_sin_tilde(self):
        r = correr("hechos.py", self.ejemplo, "--tema", "proposito")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("objetivo general", r.stdout)

    def test_archivo_inexistente(self):
        self.assertNotEqual(correr("hechos.py", RAIZ / "no-existe.md").returncode, 0)


class Paquete(unittest.TestCase):
    def test_skill_y_referencias(self):
        texto = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        cabecera = texto.split("---")[1]
        self.assertIn("name: metodologia-investigacion", cabecera)
        self.assertLessEqual(len(re.search(r"description: (.*)", cabecera)[1]), 1024)
        for ruta in re.findall(r"(?:references|scripts)/[\w-]+\.(?:md|py)", texto):
            self.assertTrue((SKILL / ruta).exists(), ruta)

    def test_manifiestos(self):
        for f in (RAIZ / ".claude-plugin").glob("*.json"):
            json.loads(f.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
