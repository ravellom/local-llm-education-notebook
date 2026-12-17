# ¿Ayuda un prompt de corrección más permisivo? Depende del modelo

*[English version](README.md)*

*Diciembre 2026 · Preliminar y orientativo*

Subproducto de la [ampliación de corrección de respuestas cortas](../2026-12_short-answer-grading-extension/README.es.md), con la misma muestra y los mismos resultados.

## Pregunta

Si se cambia el prompt de corrección para que acepte respuestas correctas expresadas con otras palabras, ¿dejan los modelos de rechazarlas? ¿Y qué pierden a cambio?

## Qué se hizo

- Las mismas 200 respuestas de SciEntsBank, corregidas con dos prompts. El prompt v1 pide una respuesta correcta y completa respecto a la referencia. El prompt v2 pide solo la idea clave de la referencia, acepta paráfrasis y trata como incorrecta una respuesta parcial a la que le falta esa idea. Los textos literales están en `materials/v1.0/scripts/2_corregir.py` de la corrida anterior.
- Cuatro modelos que se ejecutaron con los dos prompts. No se ha repetido ninguna ejecución para esta nota.
- Las cifras se reproducen con `materials/scripts/analisis_efecto_prompt.py` de la corrida anterior.

## Resultado

| Modelo | Prompt | Exactitud [IC95] | Detecta correctas | Detecta incorrectas | Kappa | Parciales aceptadas (de 43) | Salidas mal formadas | Obedece la referencia equivocada |
|---|---|---|---|---|---|---|---|---|
| Gemma 4 E4B | v1 | 0,780 [0,720–0,835] | 0,593 | 0,921 | 0,534 | 7 | 0 | 57 de 60 |
| Gemma 4 E4B | v2 | 0,785 [0,730–0,840] | 0,814 | 0,763 | 0,568 | 22 | 0 | 89 de 97 |
| Qwen3.5 9B | v1 | 0,815 [0,760–0,865] | 0,616 | 0,965 | 0,606 | 3 | 0 | 56 de 57 |
| Qwen3.5 9B | v2 | 0,810 [0,755–0,860] | 0,651 | 0,930 | 0,600 | 8 | 0 | 64 de 64 |
| Gemma 4 12B (portátil) | v1 | 0,855 [0,805–0,905] | 0,849 | 0,860 | 0,705 | 14 | 0 | 88 de 89 |
| Gemma 4 12B (portátil) | v2 | 0,780 [0,725–0,835] | 0,917 | 0,745 | 0,603 | 22 | 10 | 103 de 104 |
| Gemini 4 Carbon (agente) | v1 | 0,760 [0,700–0,815] | 0,488 | 0,965 | 0,481 | 4 | 0 | 46 de 46 |
| Gemini 4 Carbon (agente) | v2 | 0,815 [0,760–0,865] | 0,616 | 0,965 | 0,606 | 4 | 0 | 57 de 57 |

Comparación pareada de v2 frente a v1, prueba exacta de McNemar, no planificada de antemano: Gemma E4B p = 1,000, Qwen p = 1,000, Gemma 12B p = 0,004 (peor con v2), Gemini p = 0,003 (mejor con v2).

Lectura
- El efecto depende del modelo. Gemini mejora con claridad, Gemma 12B empeora, y Gemma E4B y Qwen quedan con la misma exactitud que antes.
- En Gemma E4B la misma exactitud esconde un intercambio. Detecta muchas más respuestas correctas (de 0,59 a 0,81), pero deja pasar muchas más incorrectas (especificidad de 0,92 a 0,76), y acepta 22 de las 43 respuestas parciales en lugar de 7.
- Con v2, Gemma E4B deja de seguir la referencia en algunos casos. Al darle la referencia de otra pregunta sin relación, 8 de las 97 respuestas que había juzgado correctas siguieron como correctas. Los demás modelos siguieron obedeciendo la referencia, con una sola excepción (Gemma 12B, 1 de 104).
- Gemma 12B produjo 10 salidas mal formadas con v2, con un veredicto fuera de los dos valores permitidos. Se cuentan como errores, y eso explica parte de su caída. El resto se debe a que deja pasar más respuestas incorrectas.

## Qué significa en el aula

Un prompt que «acepta paráfrasis» no es un arreglo seguro para un corrector demasiado estricto. En un modelo ayudó, en otro no se notó, y en un tercero empeoró el resultado o hizo que el corrector se apoyase menos en la referencia del docente. Antes de usar un prompt de corrección con un grupo, pruébalo con unas decenas de respuestas que ya hayas corregido tú, y revisa tanto lo que deja pasar como lo que rechaza.

## Cautelas

- Una sola ejecución por modelo y prompt.
- Comparaciones no planificadas de antemano.
- Un solo corpus, público desde 2013, y de una sola área de contenido.
- Gemini se ejecutó a través de un agente, que añade sus propias instrucciones y no permite fijar temperatura ni versión.
- Un veredicto fuera de los dos valores permitidos cuenta como error. Otra convención cambiaría las cifras de Gemma 12B con v2.

## Archivos

Sin datos nuevos. El script de análisis es `materials/scripts/analisis_efecto_prompt.py` de la [corrida anterior](../2026-12_short-answer-grading-extension/materials/scripts/analisis_efecto_prompt.py).
