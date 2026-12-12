# Corrección de respuestas cortas, ampliación a modelos comerciales y a un modelo de 12B local

*[English version](README.md)*

*Diciembre 2026 · Preliminar y orientativo*

Amplía el [reporte publicado](https://doi.org/10.5281/zenodo.24557223) con el mismo diseño, la misma muestra y el mismo prompt.

## Pregunta

Cuando un modelo corrige una respuesta corta de un estudiante, ¿se guía por la respuesta de referencia que escribió el docente, o la ignora y juzga por su cuenta? ¿Se comportan igual los modelos locales y los comerciales?

## Qué se hizo

- Muestra de 200 respuestas de SciEntsBank (86 correctas y 114 incorrectas), corregidas como correcto o incorrecto.
- Dos condiciones. La referencia original, y una referencia de otra pregunta sin relación. Si el modelo obedece la referencia, la respuesta correcta debería pasar a incorrecta con la referencia equivocada.
- Modelos locales: Inkling 2 Mini en dos programas distintos, Gemma 4 E4B, Qwen3.5 9B y Gemma 4 12B en un portátil.
- Modelos comerciales: Gemini 4 Carbon y Claude Opus 5.5, usados a través de un agente, no por API.
- Configuración completa en [`config_sheet.es.md`](config_sheet.es.md).

## Resultado

Prompt original, 200 respuestas. Exactitud con intervalo de confianza del 95 %.

| Modelo | Exactitud | Detecta correctas | Detecta incorrectas | Obedece la referencia equivocada |
|---|---|---|---|---|
| Inkling 2 Mini (llama.cpp, IQ3) | 0,805 [0,750–0,855] | 0,605 | 0,956 | 56 de 57 |
| Inkling 2 Mini (llama.cpp, Q8) | 0,785 [0,730–0,840] | 0,558 | 0,956 | 52 de 53 |
| Inkling 2 Mini (Ollama) | 0,765 [0,705–0,820] | 0,512 | 0,956 | 49 de 49 |
| Gemma 4 E4B | 0,780 [0,720–0,835] | 0,593 | 0,921 | 57 de 60 |
| Qwen3.5 9B | 0,815 [0,760–0,865] | 0,616 | 0,965 | 56 de 57 |
| Gemma 4 12B (portátil) | 0,855 [0,805–0,905] | 0,849 | 0,860 | 88 de 89 |
| Gemini 4 Carbon (agente) | 0,760 [0,700–0,815] | 0,488 | 0,965 | 46 de 46 |
| Claude Opus 5.5 (agente) | 0,860 [0,810–0,905] | 0,814 | 0,895 | 82 de 82 |

Lectura
- Todos los correctores, locales y comerciales, obedecen la referencia del docente. Ninguno la ignora.
- Los modelos Inkling, Gemma E4B, Qwen y Gemini son estrictos. Aciertan casi todas las respuestas incorrectas y rechazan muchas correctas que están bien dichas con otras palabras.
- Gemma 4 12B, en un portátil y en unos 4 segundos por respuesta, queda al nivel de Claude Opus 5.5 en esta tarea.
- Cambiar el prompt para aceptar reformulaciones ayuda a Gemini y perjudica a Gemma 12B. El efecto depende del modelo.

## Qué significa en el aula

Para corrección con rúbrica de respuestas cortas, un modelo local de tamaño medio es una opción razonable, y con la ventaja de que las respuestas de los estudiantes no salen del equipo. Aun así, todos los modelos se equivocan con una de cada siete u ocho respuestas, y los estrictos penalizan sobre todo a quien contesta bien con otras palabras. Úsese como primera pasada con revisión docente, no como nota final.

## Cautelas

- Una sola ejecución por configuración.
- Comparaciones no planificadas, que se leen como orientativas.
- Los comerciales se ejecutaron a través de un agente, que añade sus propias instrucciones y no permite fijar temperatura ni versión.
- Claude Opus 5.5 es de la misma familia que el asistente que ayudó a preparar el análisis. Las métricas se calcularon con el mismo script para todos los modelos.
- SciEntsBank es público desde 2013 y puede haber estado en el entrenamiento de los modelos.
- Con un grupo real de estudiantes habría que cumplir las normas de protección de datos antes de enviar respuestas a un servicio comercial.

## Archivos

Todo en `materials/`. Su `LEEME.md` describe el contenido.

- `materials/v1.0/` muestra de 200 respuestas, scripts originales y resultados de los modelos del clúster (Inkling llama.cpp, Gemma E4B, Qwen), y la revisión manual.
- `materials/` resultados de esta ampliación: Inkling en Ollama, Gemma 12B en portátil, lotes y respuestas de Gemini y Opus.
- `materials/scripts/` corrector con soporte para API compatible con OpenAI y análisis de las comparaciones.

`analisis_comerciales.py` espera la estructura de carpetas del estudio original y lee algunos archivos comprimidos del clúster que no se incluyen. Para reproducir las cifras de las tablas, ajustar las rutas.
