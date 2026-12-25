# Vigencia: qué se corrige del libro de 2018

Todas las páginas se cotejaron el 25-12-2026 con la edición de 2018; las que van en **negrita**, dos veces. «Criterio»: conocimiento metodológico general, sin fuente externa consultada; si va a una tesis, se busca y cita una fuente.

| Tema | Qué dice el libro | Qué se hace aquí | Respaldo |
|---|---|---|---|
| Valor p | Con 0,05 habría 95 % de seguridad al generalizar (**p. 342**) | El p mide cuán compatibles son los datos con el modelo nulo; no es la probabilidad de que la hipótesis sea cierta | Declaración de la ASA (Wasserstein y Lazar, 2016) |
| 0,06 | No se admite (**p. 342**) | Se mantiene el alfa prefijado, pero se informan p exacto, efecto e intervalo | Criterio, en línea con la ASA |
| «Aceptar» la nula | Lo usa en varios lugares (pp. 164, 596) | «No se rechaza». Ausencia de evidencia no es evidencia de ausencia | Criterio |
| p = 0,000 | Se reporta así (pp. 344, 354) | p < 0,001 | Criterio |
| Casos por grupo | A dos colas: 64 para comparar grupos, pero 27 si es un experimento (**p. 214**) | 64 también en un experimento, si se busca d = 0,5; unos 26 bastan solo para d = 0,8 (potencia 0,80; alfa 0,05) | Cálculo de `muestra.py` |
| Mínimo de 15 por grupo | Recomendación (**p. 161**) | No justifica un tamaño: se calcula la potencia | Cálculo |
| Más de 100 casos | La muestra sería normal (**p. 215**) | El teorema trata de la media muestral, no de los datos | Criterio |
| No paramétricas | Exigirían pasar a categorías (**p. 363**) | Las de rangos usan los valores ordenados; categorizar pierde información | Criterio |
| Discriminación de ítems | Grupos según el puntaje del mismo ítem (**p. 326**) | Grupos según el puntaje total, o correlación corregida | Criterio |
| Alfa de Cronbach | Medida habitual (pp. 324-325) | Añadir omega si se puede; alfa no prueba unidimensionalidad | Criterio |
| Azar en experimentos | Controlaría todas las fuentes de invalidación (**p. 165**) | No impide abandono, contagio ni sesgo de quien aplica | Criterio |
| Regresión | Asumiría causalidad (p. 349) | La causalidad la sostiene el diseño | Criterio |
| Punto medio | Categorías impares sin punto medio (**p. 289**) | Sin punto medio, el número es par | Aritmética |
| Fuerza de correlación | 0,50 media; 0,75 considerable (**p. 346**) | Se interpreta según el campo | Criterio |
| Comillas en búsquedas | Como un AND (**p. 74**) | Frase exacta; AND pide todos los términos en cualquier lugar | Criterio |
| Grupo de enfoque | 7-10 (**p. 428**) y 3-10 (**p. 455**) | Según profundidad del tema; se justifica | Contraste interno |
| Saturación | Cierre general de la muestra | No sirve igual para todo; se cuestiona en análisis temático reflexivo | Braun y Clarke (2021), doi:10.1080/2159676X.2019.1704846 |
| 70 % de acuerdo | Mínimo citado, que los autores relativizan (**p. 503**) | Referencia; no se exige en enfoques interpretativos | Criterio |
| Tamaño en lo cualitativo | No sería una limitación (**p. 590**) | Sí lo es si no alcanzó para el análisis | Criterio |
| Más de cinco objetivos | Señal de dispersión, con excepciones (**p. 50**) | Alerta, no norma | Libro |
| Resumen | Hasta 120 palabras según APA (**p. 577**) | APA 7: hasta 250 en general; manda la revista o el programa | Guías universitarias de APA 7 |
| CHERRIES | Encuestas en línea y evaluaciones económicas (**p. 575**) | Solo encuestas en línea; para lo económico, CHEERS | Criterio |
| Información parcial a participantes | Versión cercana a la verdad si la real altera resultados (**p. 403**) | Solo con aval ético y explicación posterior; nunca por decisión propia | Criterio ético |
| Grabación sin aviso | Un caso la da por cubierta por el contrato (**p. 656, n. 25**) | No se usa como modelo | Criterio ético |
| Componente cualitativo por el evaluador | Sugiere valorarlo (**p. 691**) | Solo si la pregunta lo pide | p. 614 del propio libro |

## Ética en Colombia
- Se han usado la Resolución 8430 de 1993 (consentimiento por escrito, representante legal, niveles de riesgo) y, para datos personales, la Ley 1581 de 2012. En 2026 había un proyecto de Minsalud para sustituir en parte la 8430: **comprobar si ya se expidió** antes de citarla como vigente.
- Con menores: autorización del representante y asentimiento, además del aval que pida la institución. Si la tesis es de otro país, rige su norma.
