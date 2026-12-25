# Modo auditar

## Procedimiento
0. **Clasificar el trabajo:** tesis, artículo, anteproyecto, o propuesta de intervención no aplicada. Lo que aún no toca no se reprocha. Un anexo o figura que no se entregó o no se pudo ver es **límite de la revisión**, no defecto; se nombra cuál.
1. **Leer completo** lo entregado y pedir el reglamento del programa. Si no llega, se sigue y se declara como límite: no se juzgan extensión, número de objetivos ni estructura. Anotar qué capítulos faltan: no se reprocha lo que aún no toca. Si el texto no trae páginas, se ubica por sección o tabla.
2. **Extraer literal** problema, pregunta, objetivos, hipótesis o supuestos, alcance, diseño, muestra, instrumentos, análisis y conclusiones, con su página. **Inventario de propósitos:** copiar todas las frases que dicen qué hace el trabajo («tiene por objetivo», «busca», «pretende», «se propone»), incluidas la primera frase de la introducción, el resumen, el método, la discusión y las conclusiones. Se comparan verbo, objeto, población y finalidad.
3. **Llenar la matriz de consistencia** con lo extraído, sin mejorarlo.
4. **Desglosar cada objetivo en sus términos** (por ejemplo, «pertinencia, aceptación y viabilidad» son tres) y buscar para cada uno su indicador, su resultado y su conclusión. Término sin indicador, hallazgo.
5. **Cotejar los hechos repetidos.** En todo trabajo de más de unas 5.000 palabras (un .docx se convierte antes con pandoc):
   - `python3 -I scripts/hechos.py documento.md` da la lista corta de posibles choques. **Se resuelve fila por fila**, sin saltar ninguna: coincide, se explica o no coincide. Las afirmaciones totales («íntegramente», «sin ajustes», «todos») se comparan una por una con las excepciones.
   - `--tema` (se puede repetir) para propósito, permisos, verbos en futuro, programas e IA; `--extra` para el objeto de estudio y otros términos propios.
   - Lo que no coincide va a la tabla «Hechos repetidos» (`plantillas.md`) y a hallazgos, aunque sea bajo: una cifra distinta por un caso también cuenta. Antes se comprueba que hablen de lo mismo: dos rangos pueden ser de grupos o periodos diferentes.
   - En una tesis de más de 40.000 palabras, una sola lectura omite cosas: se hace una segunda, desde el final hacia el principio y sin mirar los hallazgos de la primera, y se unen las dos. Si el usuario lo aprueba, la segunda la hace otro agente.
   - La herramienta no ve figuras ni contradicciones dichas con otras palabras: no reemplaza la lectura.
6. **Pasar las pruebas** según lo que la tesis **hace**, no solo lo que declara. Una tesis cualitativa con promedios, variables o alfa pasa las dos listas; eso no la vuelve mixta.
7. **Verificar cada hallazgo** contra el documento antes de escribirlo. Si otra lectura razonable lo salva, se baja la gravedad o se retira. **Las fortalezas se verifican igual:** no se escribe que algo coincide sin haber hecho el inventario.
8. **Entregar** en orden de gravedad y con las fortalezas que conviene conservar.

## Gravedad
- **Alta:** impide responder la pregunta, invalida una conclusión o compromete la ética.
- **Media:** debilita la justificación o confunde al jurado; se corrige sin rehacer el estudio.
- **Baja:** redacción, término o formato.

Un informe sin hallazgos altos ni medios es un resultado válido: no se sube la gravedad para llenar la tabla. Un error de cálculo es alto si cambia una conclusión, medio si está en un resultado y no la cambia, y bajo si es de copia.

La gravedad mide el **daño**, no el esfuerzo: un defecto alto puede arreglarse con una frase. Son altos un propósito doble que cambia lo que concluye la tesis y una afirmación de método que el propio documento desmiente, **si de ella depende un resultado, la validez o la ética**; si no, es media o baja. Un término del objetivo sin indicador o un producto prometido y no hecho es alto si es el aporte central, y medio si es una parte. Un defecto que la tesis declara completo baja un grado, salvo que la conclusión lo olvide. Cédulas y firmas de adultos: medio, con aviso inmediato; datos de menores: alto.

**«Por verificar»** se añade a la gravedad cuando el defecto depende de un dato que no está en el documento (base original, permisos, soportes). Un riesgo para personas o datos se avisa de inmediato, aunque esté por verificar.

Cada hallazgo lleva: ubicación, qué dice, por qué es un problema, corrección propuesta y si afecta datos ya recogidos. **Si los datos ya existen, la corrección se busca en lo que se puede sostener con ellos**, no en un diseño que ya no se puede hacer.

## Pruebas comunes
| # | Pregunta | Falla típica |
|---|---|---|
| 1 | ¿Título, pregunta y objetivo general nombran lo mismo? | Cambia la variable, la población, el verbo o la finalidad |
| 2 | ¿Cada objetivo específico aporta al general y tiene respuesta en resultados? | Objetivo huérfano |
| 3 | ¿Los objetivos son conocimiento y no tareas? (pp. 48-49) | «Aplicar», «promover». «Diseñar» vale en investigación-acción o de desarrollo que ejecuta y evalúa, y en una propuesta de intervención si el programa admite esa modalidad (criterio) |
| 4 | ¿El alcance declarado coincide con el verbo? (p. 117) Acercarse, exploratorio; caracterizar, descriptivo; asociar o comparar grupos existentes, correlacional; explicar causas o efectos, explicativo | «Descriptivo» que pregunta por influencia |
| 5 | ¿El diseño nombrado es el que se hizo? (pp. 152, 552-556) | «Experimental» sin manipulación; «investigación-acción» sin acción |
| 6 | ¿Cada apartado del marco sirve a una variable o categoría? (pp. 95-96) | Capítulos que se podrían quitar |
| 7 | ¿El marco analiza o solo enumera autores? (p. 95) | Un párrafo por autor |
| 8 | ¿Se justifica la muestra según la ruta? | Fórmula sobre muestra por conveniencia |
| 9 | ¿Las conclusiones responden preguntas y no exceden el diseño? | Causa desde correlación; generalización indebida |
| 10 | ¿La discusión vuelve al marco? (pp. 95, 589-590) | Resultados sin contraste |
| 11 | ¿Consta la ética: consentimiento, asentimiento, custodia de datos? | Nombres o fotos identificables |
| 12 | ¿Se explican los cambios del planteamiento? (p. 590) | Pregunta cambiada en silencio |
| 13 | ¿Hay un solo propósito en resumen, introducción, método, discusión y conclusiones? | Cada capítulo responde a uno distinto |
| 14 | ¿La hipótesis o el supuesto se retoma al final y se dice si se sostuvo? | Se enuncia y desaparece |
| 15 | ¿El objeto de estudio y cada concepto conservan su nombre y sus dimensiones en todo el documento? | «Modelo», «método» y «estrategia» para lo mismo |
| 16 | ¿Cada afirmación del resumen y de las conclusiones tiene un resultado que la sostenga? | Un supuesto o un antecedente contado como hallazgo |
| 17 | ¿El marco y el vacío se apoyan en fuentes citadas y en una búsqueda descrita? | «No hay estudios», sin decir dónde se buscó |
| 18 | ¿Hay limitaciones propias de este estudio, y las conclusiones las respetan? | No hay apartado, o son genéricas |

## Pruebas de consistencia interna
- **Cifras:** rehacer sumas, porcentajes y promedios; cruzar tablas entre sí y comprobar que cada promedio sea posible con las frecuencias informadas.
- **Instrumento:** contar ítems o criterios y compararlos con los del cálculo de confiabilidad.
- **Medición inicial y final:** ¿misma tarea o equivalente, misma regla de puntuación, y miden lo que pide el objetivo? ¿La tarea inicial permitía mostrar cada criterio que se puntuó?
- **Cambio según el punto de partida:** separar a quienes empezaron bajo, medio y alto. Si suben los de abajo y bajan los de arriba, discutir regresión a la media y efecto piso o techo. Contar cuántos suben, siguen igual y bajan; un promedio solo no basta.
- **Unidad de registro:** ¿estudiante, equipo o grupo? Que coincida en instrumento, tabla y conclusión.
- **Confiabilidad:** de dónde salieron los datos, en qué momento, y acuerdo entre evaluadores si se puntúa con criterio.
- **Reglas declaradas frente a anexos:** elegibilidad, azar, número de casos por etapa y respaldo mínimo de cada código. Todo caso o etapa anunciados aparecen después, o se explica su salida.
- **El mismo hecho en dos lugares:** listar sesiones, asistentes, casos, fechas, técnicas, ajustes y uso de programas o IA, y comparar lo que dice cada capítulo y anexo.
- **Listas paralelas:** los mismos indicadores o categorías en método, tablas, resultados y anexos, uno por uno.
- **Aplicado sin informar:** todo instrumento, medición o registro anunciado tiene resultados, o se dice por qué no.
- **Una cosa por otra:** se midió una variable y se concluye sobre otra (estrato por acceso a internet; asistencia por interés).
- **Pregunta y respuesta:** leer cada resultado junto a la pregunta que lo provocó. Si la pregunta ya lo sugería, no es hallazgo.
- **Quien investiga como fuente:** lo que solo consta «según la docente» se declara como recuerdo, no como registro.
- **Autoría e independencia:** de quién es cada producto analizado; si un juez es coautor o asesor; si la fuente de contraste es de la misma autoría. Si quien encarga la revisión es juez, coautor o asesor del trabajo, se avisa y se recomienda otro revisor para esa parte.
- **Notas y anexos:** buscar metas, resultados desfavorables o datos que el texto principal no menciona.
- **Tener y usar:** se comparan con la misma base. «El 60 % no usa tableta» no muestra falta de uso si el 55 % no la tiene.
- **Resumen y abstract:** dicen lo mismo entre sí y que el cuerpo.
- **Soportes contados:** tantas planillas como jueces, tantos permisos como participantes.
- **Fechas:** ordenar portada, permisos, diagnóstico, juicio de expertos, aplicación y cierre; revisar festivos y verbos en futuro sobre algo que ya ocurrió.
- **Expertos:** cotejar cada sugerencia con la versión aplicada. ¿Juzgaron este título y este instrumento?
- **Anexos y referencias:** cada remisión existe; cada cita está en la lista y al revés; la fuente trata de lo que se le atribuye. Una fuente citada al revés es media, o alta si sostiene una conclusión.

## Protección de datos en el documento
Enlaces a carpetas compartidas, cédulas, firmas, rostros, nombres de menores y programas en la nube donde se subieron datos. No se abren los enlaces: se pide a la persona autora revisar contenido y permisos.

- **Reidentificación por cruce:** comprobar si notas, códigos, condición (por ejemplo, PIAR), grupo y ciudad permiten unir un caso con una fila de la base. Se propone agregar o usar intervalos.
- **Promesa e instrumento:** comparar el consentimiento con lo que cada formulario pide de verdad (nombre junto a respuestas delicadas, grabación, plataformas, IA).
- **Pilotaje:** quienes participan en el ensayo también necesitan permiso.
- **Orden de los permisos:** aval y consentimientos frente a la fecha de recolección; cuántos se pidieron y se obtuvieron; qué se hizo con los datos de retirados y excluidos.

## Si es cuantitativa
- ¿Toda variable tiene definición conceptual y operacional, y coinciden con el instrumento? (pp. 137-139)
- ¿Confiabilidad calculada con **esta** muestra (pp. 235-236) y por cada escala?
- ¿Validez con evidencias, y no solo «lo revisaron expertos»?
- ¿Se verificaron supuestos y se trataron como relacionados los datos de antes y después?
- ¿Hay estadístico, grados de libertad, p exacto, tamaño del efecto e intervalo? ¿Son posibles juntos y con el tamaño de las tablas? Si la base está en el texto, rehacer la prueba y mirar las frecuencias esperadas.
- Si no hubo diferencia, ¿se compara el intervalo con el efecto que se buscaba?
- Pocos cursos por condición: ¿se ajustó el análisis o se declaró el límite? ¿Pudo haber contagio?
- Con un solo grupo, ¿se evita decir que el programa causó la mejora? (p. 163)
- ¿Se informa si el programa se aplicó como estaba previsto, cuántas sesiones recibió cada quien y cuántos se retiraron?
- Un solo curso por condición: el efecto del programa se confunde con el del curso y el docente. Ni ANCOVA ni multinivel lo separan; se limita la conclusión.
- Cursos completos: ¿se llama cuasiexperimento y se compara el punto de partida? (pp. 173, 187)

## Si es cualitativa
- ¿El producto corresponde al diseño declarado? (pp. 525-526)
- ¿Se sigue el rastro de segmento a código, categoría y tema? (p. 498)
- ¿La saturación, si se invoca, se demuestra?
- ¿Aparecen casos contrarios y la posición de quien investiga? (pp. 506, 597)
- ¿El rigor se prueba con acciones y no con definiciones?

## Si es investigación-acción
- ¿Cuántos ciclos hubo, y se declara si fue uno solo? (pp. 553-556)
- ¿Se ve, por sesión o etapa, qué se halló, qué se decidió y qué cambió?
- ¿Quien investiga reflexiona sobre su propia práctica y declara su doble papel?

## Si es propuesta de intervención no aplicada (criterio)
- **Dos niveles:** los objetivos del trabajo y los de la propuesta se leen por separado; no son contradicción si el texto los distingue.
- **Lo prometido está hecho:** cada modalidad, sesión, guía o recurso anunciado aparece desarrollado.
- **Misma población:** las familias o estudiantes del diagnóstico son quienes recibirán el programa, o se dice que habrá que repetirlo.
- **Necesidad y contenido:** qué dato originó cada módulo, y qué cambiaría si el diagnóstico pendiente dice otra cosa.
- **Indicador calculable:** unidad, denominador, ítem de donde sale y criterio de logro.
- **Viabilidad:** responsables, horas, costos y permisos confirmados, o dicho que faltan.
- **Tiempo verbal y alcance:** nada previsto se concluye como logrado.

## Si es estudio de caso
El libro impreso no lo desarrolla. Se revisa que el caso esté delimitado, que su elección se justifique, que haya varias fuentes y que la tesis siga a los autores que cita. Lo que dependa de esos autores queda «por verificar» hasta leerlos.

## Si es artículo
Puede no traer objetivos específicos ni marco extenso: no es falla por sí sola. Manda la guía de la revista.

## Si es mixta
- ¿Hay pregunta u objetivo de integración? (pp. 619-620)
- ¿Se declaran prioridad, secuencia, propósito y punto de mezcla? (pp. 625-626)
- ¿Hay metainferencias o dos informes pegados? (p. 661)

## Formato del informe
Hasta unas 2.500 palabras; 3.500 en una tesis doctoral; unas 1.000 en un trabajo breve, con la matriz reducida. En un informe breve, un dato que falta y no cambia la lectura es una mejora opcional, no un defecto. Tabla completa solo para la gravedad alta; media, en tabla corta (ubicación, problema y corrección; se avisa solo si afecta datos); baja, en lista. Si no hay datos recogidos, se quita esa columna y se dice una vez. Los hallazgos con la misma causa se agrupan. Las páginas del libro se confirman en un ejemplar antes de citarlas en una tesis.

1. Dictamen en tres líneas: qué sostiene la tesis, qué la pone en riesgo y qué hacer primero.
2. Matriz de consistencia extraída y tabla de hechos repetidos (en el informe, solo los que no coinciden; se dice cuántos se cotejaron).
3. Hallazgos por gravedad.
4. Fortalezas.
5. Ruta de corrección en orden de dependencia: primero pregunta y objetivos, después método, por último redacción.
6. Límites de la revisión: qué no se leyó, qué figuras o anexos no se vieron y qué no se pudo verificar.
