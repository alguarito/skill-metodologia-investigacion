# Validación

Pruebas hechas en diciembre de 2026. Los criterios de cada ronda se fijaron antes de lanzarla. Quien auditaba era otro agente de Claude, que recibía el skill y el documento, pero no la clave de defectos. Entre rondas se corrigió el skill.

## Auditar

| Ronda | Documento | Mínimo | Resultado |
|---|---|---|---|
| 3 | Estudio ficticio con 10 defectos | 9 | **Pasa:** 10 de 10 |
| 3 | Estudio ficticio bien hecho | 0 hallazgos altos infundados | **Pasa** |
| 3 | Trabajo final real, con 3 incoherencias propias | 3 | **No pasa:** 1 de 3 |
| 4 | Propuesta ficticia con 8 defectos sutiles | 7 | **Pasa:** 8 de 8 |
| 4 | Cuasiexperimento ficticio bien hecho | 0 hallazgos altos infundados | **Pasa** |
| 4 | Tesis real de 60.000 palabras | 5 de 6 | **No pasa:** 2 de 6 |
| 5 | Tesis real de 43.000 palabras | 8 de 10 | **Pasa:** 8 de 10 |
| 5 | La misma tesis de 60.000 palabras | 5 de 6 | **No pasa:** 4 de 6 |
| 6 | Trabajo real de 21.000 palabras, con 8 contradicciones sembradas en una copia | 7 | **Pasa:** 7 de 8 |
| 6 | La misma tesis de 60.000 palabras | 5 de 6 | **No pasa:** 3 de 5 (un punto de la clave estaba mal y se retiró) |
| 7 | Tesis real de 26.000 palabras, con 10 contradicciones sembradas en una copia | 9 | **Pasa:** 10 de 10 |
| 7 | El cuasiexperimento bien hecho, otra vez | 0 altos y 0 medios infundados | **Pasa** |

Los trabajos reales no se publican ni se identifican.

## Diseñar, explicar y citas

- Diseñar y explicar pasaron en la ronda 3, sin errores de fondo ni datos inventados.
- Se cotejaron 99 citas de página con el libro: 86 estaban respaldadas, 12 lo estaban en parte y 1 era equivocada. Las 13 se corrigieron.

## Qué no demuestran estas pruebas

- Son pocos casos, casi todos de educación, y las claves las preparó el mismo proyecto.
- Una contradicción sembrada suele ser más fácil de ver que una real.
- La doble lectura que se pide en tesis de más de 40.000 palabras **no se ha probado**.
- La pregunta de auditoría «Tener y usar» se añadió después de la última ronda.
- Los resultados pueden cambiar con otro modelo.
- La versión pública se adaptó de la que se probó: se quitaron referencias a herramientas personales. Se comprobó con el [estudio ficticio](../ejemplos/estudio-ficticio.md) y su [informe](../ejemplos/informe-de-auditoria.md), que no repiten las siete rondas.
