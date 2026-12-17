# Ficha de configuración

*[English version](config_sheet.md)*

## Datos
- SciEntsBank (SemEval-2013 Task 7), `nkazi/SciEntsBank`, CC BY 4.0, partición test_ua
- Muestra de 200 respuestas estratificada (86 correctas, 114 incorrectas), semilla 42, de cinco categorías a dos
- Condición contrafactual, referencia de otra pregunta entre las 10 menos similares léxicamente (semilla 43)

## Modelos
| Modelo | Versión o digest | Cuantización | Ejecución | Equipo |
|---|---|---|---|---|
| Inkling 2 Mini | GGUF Unsloth | UD-IQ3_XXS y UD-Q8_K_XL | llama.cpp b12669 | Clúster, A100 80 GB |
| Inkling 2 Mini | digest 2b942cf76646 | IQ4_NL | Ollama 0.40.18 | Clúster, A100 80 GB |
| Gemma 4 E4B | (completar) | (completar) | (completar) | Clúster |
| Qwen3.5 9B | (completar) | (completar) | (completar) | Clúster |
| Gemma 4 12B | `gemma4:12b`, ID de Ollama 6114515d63c1 (8,0 GB), 11,9B parámetros | Q4_K_M | Ollama 0.40.21 (comprobada el 17 de diciembre, las ejecuciones fueron el 11) | Portátil (modelo por completar) |
| Gemini 4 Carbon | «Gemini 4 Carbon (Medium)» | no aplica | Antigravity CLI | Servicio comercial |
| Claude Opus 5.5 | «Claude Opus 5.5 (Medium)» | no aplica | Antigravity CLI | Servicio comercial |

## Parámetros
- Locales por Ollama o llama.cpp. Gemma 12B con temperatura 0, contexto 8192, 1500 tokens máximos. El modelo admite razonamiento y lo trae activado por defecto en Ollama. En estas ejecuciones no se activó, y ninguna de las 800 salidas contiene texto de razonamiento (como máximo 74 tokens de salida).
- Comerciales, lotes de 20 respuestas por condición, sin control de temperatura. En las 20 primeras respuestas, el veredicto por lote y respuesta a respuesta coincidió 20 de 20 para Gemini.

## Prompt
Dos versiones, v1 y v2. Textos literales en los materiales de la corrida.

## Métricas y análisis
Exactitud, F1 macro, kappa de Cohen, sensibilidad, especificidad, IC95 por bootstrap (2000 remuestreos, semilla 1), McNemar exacto para comparaciones pareadas y Fisher para nominales. Todas las comparaciones son no planificadas.

## Fecha de ejecución
Diciembre 2026.

## Declaración de uso de IA
Análisis y redacción asistidos por Claude. Las métricas las calcula un script único que se aplica por igual a todos los modelos. Revisión final por el autor.
