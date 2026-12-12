# Materiales de la versión 1.1 del reporte orientativo «Inkling 2 Mini como corrector local de respuestas cortas»

Autor: Raidell Avello Martínez (ORCID 0000-0001-7200-632X) · Universidade da Coruña · CITIC · diciembre de 2026 · CC BY 4.0
Complementa IALS-E4_materiales.zip (versión 1.0), que contiene la muestra, los scripts originales y los resultados de la versión 1.0.

- `inkling_ollama/inkling-2-mini-26b-a5b-razona.jsonl`: Inkling 2 Mini IQ4_NL en Ollama 0.40.18 (A100), prompt v1, 400 líneas.
- `portatil/gemma4-12b.jsonl`, `portatil/gemma4-12b_v2.jsonl`: Gemma 4 12B en Ollama en el portátil del autor, prompts v1 y v2.
- `comerciales/gemini_v1/`, `comerciales/gemini_v2/`, `comerciales/opus_v1/`: lotes enviados al agente (lote_XX_o.md original, lote_XX_c.md contrafactual) y respuestas (res_lote_XX_*.jsonl). En Gemini v1, los ítems 1-20 se corrigieron ítem a ítem (`comerciales/gemini_v1/item_a_item/`) y además en bloque (`comerciales/gemini_v1/lote_control/`).
- `scripts/2_corregir_api.py`: versión del corrector con soporte para API compatible con OpenAI (no usado para los comerciales, que se ejecutaron con Antigravity CLI).
- `scripts/analisis_comerciales.py`: reproduce las cifras de las secciones 5.5-5.7. Espera la estructura de carpetas del estudio original (ver comentarios).
