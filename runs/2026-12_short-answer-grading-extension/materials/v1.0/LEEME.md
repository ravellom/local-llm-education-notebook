# IALS-E4 · Materiales del reporte orientativo «Inkling 2 Mini como corrector local de respuestas cortas»

Autor: Raidell Avello Martínez (ORCID 0000-0001-7200-632X) · GII, Universidade da Coruña · CITIC · v1.0 · 25/11/2026
Licencia de estos materiales: CC BY 4.0. Los ítems proceden de SciEntsBank (Dzikovska et al., 2013; versión `nkazi/SciEntsBank`, CC BY 4.0).

## Contenido
- `datos/muestra_test_ua.jsonl`: 200 ítems de la partición test_ua (semilla 42) con pregunta, referencia, respuesta, etiquetas de 5 y 2 clases y la referencia contrafactual (otra pregunta; semilla 43) con su similitud Jaccard.
- `resultados/*.jsonl`: una línea por ítem y condición (original/contrafactual), 400 por fichero, con veredicto, justificación, salida cruda, tokens, segundos y motivo de fin.
  - `inkling-2-mini-ud-iq3_xxs-razona.jsonl`, `inkling-2-mini-ud-q8_k_xl-razona.jsonl`: Inkling 2 Mini, prompt v1.
  - `gemma4-e4b.jsonl`, `qwen3-5-9b.jsonl`: modelos de referencia, prompt v1.
  - `gemma4-e4b_v2.jsonl`, `qwen3-5-9b_v2.jsonl`: modelos de referencia, prompt v2.
- `scripts/`: preparación de datos (1), corrección (2 y órdenes Slurm), análisis (3, 4) y selección de la muestra de revisión manual (5). Ver `README_ejecucion.md`.
- `revision_manual/`: hoja ciega en blanco, hoja revisada por el autor, clave modelo/condición y resultados.

## Configuración
- Inkling 2 Mini: GGUF de `unsloth/Inkling-2-Mini-GGUF` (commit 8078d149286eec7193795413b9e0643da6d11fa1 registrado para Q8_K_XL; IQ3_XXS sin metadatos de revisión), llama.cpp b12669, razonamiento activado con `reasoning_effort` por defecto de la plantilla (0,9), esquema JSON estricto, temperatura 0, 12 000 tokens máx., contexto 8192.
  - SHA256 UD-IQ3_XXS: fd9ccedae17c1bb89744612fbb46730b5275f2a342133d0419776bd1ae311657
  - SHA256 UD-Q8_K_XL: 2da51788d43a17e1f033bec420fa83ba9cb87ac1f0130dc9135a4d2ed2678b68
- Gemma 4 E4B (`gemma4:e4b`, digest dc35e8d9c606) y Qwen3.5 9B (`qwen3.5:9b`, digest 56671c2ab938): Ollama 0.40.14, temperatura 0, sin razonamiento, contexto 8192, 1500 tokens máx.
- Hardware: un nodo NVIDIA A100 80 GB del clúster del CITIC; una ejecución por configuración.
