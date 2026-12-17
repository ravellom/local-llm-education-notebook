# Protocolo: más borradores por respuesta y acuerdo como comprobación, con un corrector local pequeño

*[English version](2026-12_time-and-verification-protocol.md)*

**Estado.** Queda fijado por el commit que añade este archivo. Cualquier cambio posterior se añade como enmienda fechada, sin editar este texto. Todavía no se ha ejecutado nada de este protocolo.

## Pregunta

¿Puede un modelo local pequeño, con más tiempo por respuesta, corregir con más fiabilidad respuestas cortas respecto a la referencia del docente? «Más tiempo» significa varios borradores independientes por respuesta. El acuerdo entre borradores se usa como una comprobación automática barata, para marcar las respuestas que deberían pasar al docente.

## Hipótesis

- H1. La votación por mayoría sobre 9 borradores es más exacta que un solo borrador.
- H2. Las respuestas en las que todos los borradores coinciden se corrigen con más exactitud que el resto, de modo que el acuerdo permite señalar las que necesitan revisión del docente.

## Datos

- SciEntsBank (SemEval-2013 Task 7), `nkazi/SciEntsBank`, CC BY 4.0, partición test_ua, cinco categorías reducidas a correcta e incorrecta como en la corrida anterior.
- Una muestra nueva de hasta 200 respuestas, sin solapamiento con las 200 usadas en las corridas anteriores de corrección de respuestas cortas, estratificada igual. Si hay menos disponibles, se usan todas las disponibles y se informa del número.
- Semilla de muestreo 101 (propuesta, por confirmar antes del commit). El script de muestreo se añade al repositorio en el mismo commit que los resultados, y se publica la lista de ids seleccionados.
- Las 200 respuestas anteriores no se usan para confirmar, solo para comprobar que el procedimiento funciona.

## Modelo y equipo

- Gemma 4 12B (`gemma4:12b`, ID de Ollama 6114515d63c1, 11,9B parámetros, Q4_K_M) en Ollama 0.40.21, en el portátil del autor. La versión usada en las corridas anteriores del 11 de diciembre no se anotó en su momento. El modelo del portátil y la versión de Ollama se confirman de nuevo antes de la primera ejecución y se informan.
- Contexto de 8192 tokens como en las corridas anteriores. El razonamiento está desactivado en todas las ramas salvo la exploratoria de abajo.
- Prompt v1 de las corridas anteriores, sin cambios. No se ajusta después de ver los resultados.

## Diseño

- 9 borradores independientes por respuesta, muestreados con temperatura 0,7, y se registra la semilla de cada borrador.
- Votación por mayoría sobre los primeros k borradores, con k = 1, 3, 5 y 9. Los subconjuntos están anidados, así que las condiciones comparten sorteos.
- Condición de referencia, una ejecución extra con k = 1 y temperatura 0 como en las corridas anteriores, para separar el efecto del muestreo del efecto de la votación.
- Condición contrafactual (referencia de otra pregunta sin relación, elegida con la semilla 102) solo para k = 1 y k = 9.
- Rama exploratoria, k = 1 con temperatura 0 y razonamiento activado, para ver si el razonamiento del modelo es una forma más barata de invertir tiempo que los borradores extra. El modelo admite razonamiento y lo trae activado por defecto en Ollama. Las corridas anteriores lo tenían desactivado, y ninguna de las 800 salidas de las ejecuciones del portátil contiene texto de razonamiento.
- Verificación por acuerdo. Una respuesta es «unánime» cuando los 9 borradores coinciden. El resto quedan «marcadas».
- Un veredicto distinto de correcta e incorrecta, o una salida ilegible, cuenta como error y como voto para ninguna clase.

## Resultados que se miden

- Principal. Exactitud de la votación por mayoría con k = 9 frente al borrador único con k = 1 y temperatura 0.
- Secundarios. Exactitud, kappa, sensibilidad y especificidad para cada k. Exactitud entre las respuestas unánimes, exactitud entre las marcadas y proporción de marcadas. Segundos por respuesta y tiempo total por condición. Fidelidad a la referencia, como proporción de las respuestas juzgadas correctas que pasan a incorrectas con la referencia sin relación.

## Comparaciones planificadas

1. Confirmatoria (una sola). Exactitud con k = 9 frente a k = 1 con temperatura 0, prueba exacta de McNemar, bilateral, alfa 0,05.
2. Descriptiva, sin afirmación confirmatoria. Exactitud entre respuestas unánimes frente a marcadas, con intervalos de confianza del 95 % por bootstrap (2000 remuestreos, semilla 1). Exactitud en función de k.
3. Descriptiva. Coste en tiempo por respuesta para cada k y para la rama con razonamiento. Exactitud de la rama con razonamiento frente a k = 1 y k = 9, sin afirmación confirmatoria.

Cualquier otra comparación que se haga después se informa como no planificada.

## Presupuesto de tiempo

Con unos 4 segundos por respuesta para un borrador en el portátil en la corrida anterior, 9 borradores para 200 respuestas deberían llevar unas 2 horas, y la condición contrafactual otro tanto. El presupuesto es una noche de portátil. La rama con razonamiento no se estima, porque se desconoce la longitud del razonamiento. Su tiempo se mide y se informa.

## Exclusiones y parada

- No se excluye ninguna respuesta después de ver los resultados.
- Si una ejecución falla a medias, se reanuda, no se reinicia con otros ajustes.
- Una sola ejecución de todo el diseño. No se prevén repeticiones.

## Informe de resultados

Los resultados se publican en este repositorio como corrida preliminar, con la ficha de configuración y los scripts. Si el resultado justifica un artículo, el análisis confirmatorio se informa en el artículo tal como se define aquí.

## Limitaciones conocidas

Un modelo, una tarea, un corpus público desde 2013 y una sola ejecución. El acuerdo entre borradores del mismo modelo puede ser alto y aun así equivocado.
