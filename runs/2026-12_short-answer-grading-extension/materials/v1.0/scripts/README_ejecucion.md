# IALS-E4 — Corrección de respuestas cortas con LLM locales (SciEntsBank, clúster CITIC)
Estudio independiente (no asociado al libro vivo). Pregunta: fiabilidad de los LLM locales (Inkling 2 Mini, Gemma 4 E4B, Qwen3.5 9B)
al corregir respuestas cortas frente a etiquetas de expertos, y fidelidad de sus veredictos (prueba contrafactual).

## Diseño (borrador a validar)
- Corpus: SciEntsBank (HF `nkazi/SciEntsBank`, CC BY 4.0), `test_ua` (540), muestra estratificada de 200, semilla 42. 5-way → 2-way (correct vs resto).
- Condiciones por ítem: `original` (referencia real) y `contrafactual` (referencia de OTRA pregunta: incompatible por construcción).
- Métricas: exactitud, F1 macro, kappa de Cohen (2-way), s/ítem, tokens, % salidas mal formadas; fidelidad: % de ítems «correct» que pasan a «incorrect» con la referencia incompatible.
- Limitaciones a declarar: contaminación posible (público desde 2013), solo inglés, 2-way, referencia contrafactual de otra pregunta (no minimal edit).
- Pendiente de decidir: prompt único en inglés vs español; temperatura 0; si se analiza la justificación (¿cita la referencia sustituida?) a mano o con juez.

## Pasos
1. Portátil: `scp -r IALS-E4 USUARIO@CLUSTER:~/ials-e4`.
2. Clúster (login, con red): `cd ~/ials-e4 && $HOME/ials-inkling/env/bin/pip install datasets pandas pyarrow && $HOME/ials-inkling/env/bin/python 1_preparar_datos.py --split test_ua --n 200 --salida datos/muestra_test_ua.jsonl`
   (el script imprime las columnas reales; si el nombre de alguna difiere, ajustar CAND).
3. Prueba corta: `LIMITE=20 sbatch 2_ronda_inkling.slurm`, revisar `resultados/job-*/resultados/*.jsonl` y `python 3_analisis.py ...`.
4. Ronda completa: `sbatch 2_ronda_inkling.slurm` y `sbatch 2_ronda_ollama.slurm` (antes: `ollama list` y ajustar MODELOS/OLLAMA_BIN).
5. Traer (PowerShell, desde esta carpeta): `scp USUARIO@CLUSTER:~/ials-e4/resultados/job-<ID>.tgz .\resultados_cluster\` y analizar.
Probado solo con datos sintéticos y servidor simulado (el formato de columnas de HF y de `response_format` en llama-server sin verificar).
