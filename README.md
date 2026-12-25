# Metodología de la investigación: un skill para Claude

[![Pruebas](https://github.com/alguarito/skill-metodologia-investigacion/actions/workflows/pruebas.yml/badge.svg)](https://github.com/alguarito/skill-metodologia-investigacion/actions/workflows/pruebas.yml)
[![Textos: CC BY-SA 4.0](https://img.shields.io/badge/textos-CC%20BY--SA%204.0-blue)](LICENSE)
[![Scripts: MIT](https://img.shields.io/badge/scripts-MIT-green)](LICENSE-CODE)

Skill en español para **diseñar, auditar y explicar** la metodología de una investigación cuantitativa, cualitativa o mixta. Está pensado para estudiantes de posgrado, docentes que investigan, asesores y jurados.

*A Spanish-language Claude skill to design, audit and explain research methodology (quantitative, qualitative and mixed). See [English summary](#english-summary).*

## Qué hace

| Modo | Se le entrega | Devuelve |
|---|---|---|
| **Diseñar** | Una idea, un tema o un problema | Matriz de consistencia y decisiones justificadas |
| **Auditar** | Una tesis, un capítulo, un anteproyecto o un artículo | Hallazgos con ubicación, gravedad y corrección |
| **Explicar** | Una duda de concepto | Respuesta corta, ejemplo y página de referencia |

Incluye dos scripts de Python sin dependencias:

- `hechos.py` busca posibles contradicciones dentro de un documento largo: cifras, asistencia, duraciones, umbrales y fechas.
- `muestra.py` calcula tamaños de muestra y el efecto que se alcanza a detectar.

Hay un [estudio ficticio con errores](ejemplos/estudio-ficticio.md) y [el informe que produjo el skill](ejemplos/informe-de-auditoria.md).

## Instalación

### Claude Code, como plugin

```text
/plugin marketplace add alguarito/skill-metodologia-investigacion
/plugin install metodologia-investigacion@metodologia-investigacion
```

### Claude Code, copiando la carpeta

```bash
git clone https://github.com/alguarito/skill-metodologia-investigacion.git
mkdir -p ~/.claude/skills
cp -R skill-metodologia-investigacion/skills/metodologia-investigacion ~/.claude/skills/
```

### Claude en la web o en la aplicación

Descargar `metodologia-investigacion.zip` de la [última versión](https://github.com/alguarito/skill-metodologia-investigacion/releases/latest) y subirlo en [claude.ai/customize/skills](https://claude.ai/customize/skills/yours). Después se activa.

## Uso

Se escribe el pedido con palabras corrientes. En Claude Code también se puede invocar con `/metodologia-investigacion:metodologia-investigacion` (plugin) o `/metodologia-investigacion` (carpeta copiada).

- «Tengo esta idea de tesis: … Ayúdame a plantear el problema y la matriz de consistencia».
- «Audita este capítulo de metodología».
- «¿Qué diferencia hay entre cuasiexperimento y preexperimento?».
- «¿Cuántos estudiantes necesito para comparar dos grupos?».

Los scripts también funcionan solos, con Python 3.9 o posterior:

```bash
python3 skills/metodologia-investigacion/scripts/hechos.py ejemplos/estudio-ficticio.md
python3 skills/metodologia-investigacion/scripts/muestra.py grupos --d 0.5
```

Un archivo de Word se convierte antes: `pandoc tesis.docx -t markdown -o tesis.md`.

## Qué tan bien funciona

Se probó por rondas, con criterios fijados antes de cada una:

- Pasó cinco casos con una clave de 8 o 10 defectos: 10 de 10, 8 de 8, 8 de 10, 7 de 8 y 10 de 10.
- No dio falsas alarmas graves en los dos estudios bien hechos.
- **No pasó un trabajo final real** (1 de 3 incoherencias, antes de las últimas correcciones).
- **No pasó una tesis de 60.000 palabras** en ninguno de tres intentos.

Los resultados completos y lo que no demuestran están en [docs/validacion.md](docs/validacion.md).

## Límites

- No reemplaza a quien asesora, al comité de ética ni al jurado. Todo hallazgo se comprueba en el documento.
- En trabajos muy largos omite contradicciones: conviene auditar por partes y hacer más de una lectura.
- No lee bien la información que está solo en figuras, y no comprueba por su cuenta las fuentes citadas.
- Las normas del programa académico mandan sobre lo que diga el skill.
- El apartado de ética menciona normas de Colombia. En otro país rigen las suyas.

## Privacidad

Los scripts trabajan en el computador donde se ejecutan y no envían nada. **Claude sí procesa el texto que se le entrega**, según las condiciones de la cuenta que se use. Antes de auditar una tesis ajena hace falta permiso, y conviene quitar nombres, documentos de identidad y datos de menores.

## Fuente y derechos

Los criterios se apoyan en:

> Hernández-Sampieri, R. y Mendoza Torres, C. P. (2018). *Metodología de la investigación: las rutas cuantitativa, cualitativa y mixta*. McGraw-Hill.

El repositorio **no contiene el libro ni fragmentos de él**: recoge ideas en redacción propia, con la página para consultarlas. Es un proyecto independiente, sin relación ni aval de sus autores, de McGraw-Hill ni de Anthropic. Donde el skill se aparta del libro, lo dice en [vigencia.md](skills/metodologia-investigacion/references/vigencia.md). Las páginas corresponden a la edición de 2018; antes de citarlas hay que confirmarlas en un ejemplar.

## Contenido

```text
skills/metodologia-investigacion/
├── SKILL.md            instrucciones y reglas
├── references/         diseñar, auditar, rutas, vigencia y plantillas
└── scripts/            hechos.py y muestra.py
ejemplos/               estudio ficticio y su auditoría
docs/validacion.md      pruebas, resultados y fallos
tests/                  pruebas automáticas de los scripts
```

## Participar

Los errores y las propuestas se reciben en [Issues](https://github.com/alguarito/skill-metodologia-investigacion/issues). Antes conviene leer [CONTRIBUTING.md](CONTRIBUTING.md). **No se deben publicar tesis ni datos personales.**

## Autoría, cita y licencia

Alvaro Cardenas Orozco ([ORCID 0000-0003-1820-301X](https://orcid.org/0000-0003-1820-301X)). Elaborado y probado con ayuda de Claude. Los datos para citarlo están en [CITATION.cff](CITATION.cff).

- Textos: [CC BY-SA 4.0](LICENSE).
- Scripts y pruebas (`scripts/` y `tests/`): [MIT](LICENSE-CODE).

## English summary

This Claude skill, written in Spanish, helps to **design** a study (consistency matrix and justified decisions), **audit** a thesis or paper (located, graded findings with fixes) and **explain** methodology concepts. Its criteria draw on Hernández-Sampieri and Mendoza (2018), paraphrased with page references; the book is not included, and the project is not affiliated with its authors or publisher. It missed the pass mark in all three attempts on a 60,000-word thesis, so long documents need several passes. Install it in Claude Code with the two `/plugin` commands above.
