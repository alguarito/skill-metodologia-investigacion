# Ruta cuantitativa: decisiones

## Diseño
1. ¿Se provoca la causa? No: **no experimental**. Un momento, transversal; varios, longitudinal (pp. 174-180).
2. Sí, con un solo grupo: **preexperimento**. Muestra cambio, no su causa (p. 163).
3. Sí, con grupos ya formados: **cuasiexperimento** (p. 173).
4. Sí, con asignación al azar o emparejamiento: **experimento** (p. 173).

Longitudinal: muestras distintas de una población, tendencia; de una subpoblación, cohorte; los mismos casos, panel (pp. 180-183). «Cohorte» tiene otro sentido en salud: declararlo.

**Afirmar causa exige** que la causa sea anterior, que ambas varíen juntas, que el vínculo sea verosímil y que se descarten explicaciones rivales (pp. 158, 179).

**Amenazas que se revisan una a una** (pp. 159-160): sucesos externos, maduración, efecto de la preprueba, instrumento inestable, grupos desiguales, puntajes extremos, abandono, contagio entre grupos, trato distinto. En una escuela pesan sobre todo la maduración, el contagio entre cursos y que el docente sea también el investigador.

## Variables e hipótesis
- «Independiente» y «dependiente» solo si hay hipótesis causal (p. 128).
- Dirección solo con respaldo previo, y fijada antes de ver los datos (pp. 6, 129-130).
- Definición conceptual (qué es) y operacional (cómo se mide) para toda variable, haya o no hipótesis (pp. 137-139).
- Mediadora: transmite el efecto. Moderadora: cambia su fuerza o sentido. No se mezclan.

## Muestra
- Se declaran unidad de muestreo, unidad de análisis, población delimitada y criterios (pp. 198-199).
- Probabilística para estimar o generalizar; dirigida cuando importa el tipo de caso o el acceso manda, sin extender resultados (pp. 201-202, 215, 433).
- Asignar al azar no es seleccionar al azar (p. 202).
- Procedimiento: simple, sistemático, estratificado (segmentos pequeños o por comparar) o por conglomerados (casos agrupados) (pp. 205-210).
- Tamaño: `scripts/muestra.py`. Para comparar o relacionar manda la potencia, no la fórmula de proporciones.

## Instrumento
- Cadena: variable, dimensión, indicador, ítem, categorías (p. 243).
- Un instrumento traducido no queda validado por traducirlo (p. 237).
- Ítems con una sola idea, sin inducir, con opciones exhaustivas, excluyentes y equilibradas (pp. 251-261).
- Piloto con personas parecidas; se informa qué cambió.
- Nivel de medición por preguntas: ¿hay orden?, ¿distancias iguales?, ¿cero real? (pp. 247-250). Un ítem Likert es ordinal; la suma o el promedio de varios suele tratarse como intervalo, y se justifica (criterio).

## Prueba estadística
Decidir por: propósito, número de grupos, independientes o relacionados, tipo de variable y supuestos (p. 373).

| Propósito | Numérica | Ordinal o supuestos no sostenibles | Nominal |
|---|---|---|---|
| Dos grupos independientes | t (Welch si las varianzas difieren) | Mann-Whitney | Chi-cuadrada o Fisher |
| Antes y después | t pareada | Wilcoxon | McNemar |
| Tres o más independientes | ANOVA y contrastes | Kruskal-Wallis | Chi-cuadrada |
| Tres o más relacionados | ANOVA de medidas repetidas | Friedman | Q de Cochran |
| Asociación | Pearson, si es lineal | Spearman o Kendall | V de Cramer |
| Predicción | Regresión lineal | Regresión ordinal | Regresión logística |

Dos grupos con preprueba y posprueba: ANCOVA o ANOVA mixto. Si los grupos no se asignaron al azar, ANCOVA no corrige que fueran distintos: se informa el punto de partida y se limita la conclusión. Muchos cursos: modelo multinivel. Con uno por condición, ningún modelo separa programa y curso. (Welch, Fisher, ordinal, logística y multinivel son agregados al libro.)

**Se informa:** n y datos perdidos, descriptivos, supuestos, estadístico y grados de libertad, p exacto, tamaño del efecto con intervalo y lectura en palabras del problema.
