# Cuaderno de IA local para educación

*[English version](README.md)*

Cuaderno abierto de pruebas con modelos de IA que se ejecutan en equipos propios (locales) y su comparación con modelos comerciales, aplicadas a tareas docentes. Cada carpeta de `runs/` es una prueba concreta, con su configuración, resultados y comentarios.

**Estado de los contenidos.** Todo lo que hay aquí es preliminar y orientativo. Son pruebas pequeñas, de una sola ejecución en la mayoría de los casos, sin comparaciones planificadas de antemano. Sirven para orientar y para generar hipótesis, no para sacar conclusiones firmes. Las pruebas finales, con diseño previo, se publican en artículos y congresos, no aquí.

**Sin DOI a propósito.** Este repositorio no genera DOI ni está conectado con Zenodo. Los trabajos con DOI están listados en [`published/`](published/INDEX.es.md), con enlace a su registro.

## Corridas

| Fecha | Corrida | Pregunta | Resumen |
|---|---|---|---|
| 2026-12 | [Corrección de respuestas cortas, ampliación](runs/2026-12_short-answer-grading-extension/README.es.md) | ¿Un corrector comercial también obedece la referencia del docente? | Todos los correctores probados, locales y comerciales, siguen la referencia. Un modelo de 12B en portátil iguala a Claude Opus 5.5 en esta tarea. |
| 2026-12 | [¿Ayuda un prompt de corrección más permisivo?](runs/2026-12_prompt-effect-short-answer-grading/README.es.md) | Si el prompt acepta paráfrasis, ¿dejan los correctores de rechazar respuestas correctas? | Depende del modelo. Ayudó a Gemini, perjudicó a Gemma 12B y apenas cambió a Qwen. En Gemma E4B cambió respuestas correctas rechazadas por incorrectas aceptadas. |

## Cómo está organizado

- `runs/` una carpeta por prueba, con `README.es.md` (resultado y comentarios) y `config_sheet.es.md` (configuración completa).
- `template/` plantilla para abrir una corrida nueva.
- `protocols/` protocolos planificados antes de ejecutar pruebas finales. Cada protocolo queda fijado con un commit fechado.
- `published/` índice de los trabajos con DOI.

## Uso e interpretación

Los resultados dependen del modelo, de su versión y cuantización, del equipo y del prompt. No son comparaciones generales entre modelos. Para uso docente, léanse como una indicación de qué merece probarse, siempre con revisión humana.

Cada texto tiene su versión en inglés al lado (`.md`).

## Licencia

Textos y figuras, CC BY 4.0. Código, MIT. (Pendiente de confirmar.)
