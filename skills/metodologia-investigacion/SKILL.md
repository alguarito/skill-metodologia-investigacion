---
name: metodologia-investigacion
description: Diseña, audita y explica la metodología de una investigación (cuantitativa, cualitativa o mixta), de la idea al protocolo y al informe. Revisa la coherencia entre problema, preguntas, objetivos, hipótesis, alcance, diseño, muestra, instrumentos, análisis y conclusiones; arma la matriz de consistencia y la de operacionalización; calcula tamaños de muestra. Se apoya en Hernández-Sampieri y Mendoza (2018), con página, y separa lo que dice el libro de lo que hoy se corrige. Usar cuando alguien diga «Sampieri», «metodología», «plantea el problema», «revisa los objetivos», «qué diseño uso», «qué alcance tiene», «tamaño de muestra», «matriz de consistencia», «operacionaliza», «audita esta tesis», «revisa el capítulo III», «qué prueba estadística» o «explícame qué es…» sobre investigación. No cubre revisiones sistemáticas (PRISMA) ni búsqueda en bases de datos.
license: CC-BY-SA-4.0 (textos) y MIT (scripts)
---

# Metodología de la investigación

Tres modos. Si el pedido no deja claro cuál, se elige por lo que entregó la persona: una idea, **diseñar**; un documento, **auditar**; una duda, **explicar**.

| Modo | Entrada | Salida | Leer |
|---|---|---|---|
| **Diseñar** | Idea, tema o problema | Matriz de consistencia y decisiones justificadas | `references/disenar.md` |
| **Auditar** | Tesis, capítulo, anteproyecto o artículo | Hallazgos con ubicación, gravedad y corrección | `references/auditar.md` |
| **Explicar** | Pregunta de concepto | Respuesta corta, ejemplo propio y página | La referencia del tema |

Según la ruta se lee además `references/cuantitativa.md` o `references/cualitativa-y-mixta.md`. Antes de dar una cifra, un umbral o una regla estadística se consulta `references/vigencia.md`. Las matrices están en `references/plantillas.md`.

## Reglas

1. **El problema manda.** Ruta, alcance, diseño, muestra y análisis se derivan de él, en ese orden. Nunca se empieza por la técnica o el programa.
2. **La institución decide la forma.** Extensión, número de objetivos, normas y formato los fija el reglamento del programa. Se pide antes de auditar; si no está, se dice.
3. **Tres voces separadas:** lo que dice el libro, con página; lo que se corrige hoy, con su razón; y el criterio de quien revisa. No se atribuye al libro lo que no dice.
4. **Página:** se cita el folio impreso de la edición de 2018. La edición de 2023 no se ha cotejado: si una tesis la cita, sus páginas quedan «por verificar». Antes de citar en una tesis, la página se confirma en un ejemplar. Las citas del skill se cotejaron con la edición de 2018 el 25-12-2026 (el libro no viene con el skill); el libro no respalda lo que aquí va marcado como «criterio».
5. **Nada se inventa:** ni datos, ni autores, ni resultados, ni DOI. Lo que falta se marca «falta».
6. **La tesis es de quien la firma.** Se orienta, se revisa y se proponen redacciones; las decisiones de fondo las toma la persona autora.
7. **Personas y datos:** códigos o seudónimos. Con menores, autorización del representante y asentimiento. Ningún documento se sube a otro servicio externo sin el «sí» explícito de quien lo entregó.
8. **El original no se toca.** Se trabaja en una copia y el informe se escribe en un archivo aparte.
9. El libro no se copia aquí ni se entrega a terceros: el skill guarda criterios en redacción propia. Si alguien necesita el texto, se le remite a la obra.

## Con qué se conecta

Si están disponibles, se usan otras herramientas para lo que este skill no hace. Ninguna es obligatoria.

- Revisión sistemática, estado del arte y ecuaciones de búsqueda: un skill de revisión de literatura.
- Cálculos estadísticos con datos reales: Python, R, jamovi u otro programa.
- Análisis cualitativo: ATLAS.ti, NVivo, MAXQDA u otro programa.
- Entrega en Word con comentarios o control de cambios: un skill de documentos .docx.

## Hechos repetidos

Las rutas `scripts/` y `references/` son relativas a la carpeta de este skill.

`python3 -I scripts/hechos.py documento.md` señala posibles choques entre lo que una tesis larga dice de un mismo dato en lugares distintos. Es obligatorio al auditar más de unas 5.000 palabras (paso 5 de `auditar.md`); en textos más cortos es opcional y también sirve. El script trabaja en el computador donde se ejecuta y no envía nada.

## Tamaño de muestra

`python3 -I scripts/muestra.py proporcion|correlacion|grupos -h`. Con cursos completos se añaden `--conglomerado` e `--icc`; si el número de casos ya está fijo, `grupos --n 34` da el efecto que se alcanza a detectar. Siempre se informan los parámetros usados. No sirve para justificar una muestra cualitativa ni vuelve representativa una muestra por conveniencia.

## Vacíos declarados

El libro remite a capítulos en línea que no se han leído: estudio de caso, cuasiexperimentos específicos, fórmulas de muestra, muestreo mixto y criterios de calidad ampliados. En esos temas se usa otra fuente y se dice cuál. Tampoco hay aquí una norma sobre número de referencias: la fija el programa.

Fuente: Hernández-Sampieri, R. y Mendoza Torres, C. P. (2018). *Metodología de la investigación: las rutas cuantitativa, cualitativa y mixta*. McGraw-Hill.
