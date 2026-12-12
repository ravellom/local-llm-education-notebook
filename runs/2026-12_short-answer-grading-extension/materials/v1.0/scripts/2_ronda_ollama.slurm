#!/bin/bash
#SBATCH --job-name=e4-ollama
#SBATCH --output=%x-%j.out
#SBATCH --partition=main
#SBATCH --gres=gpu:a100:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=48G
#SBATCH --time=04:00:00
# Gemma 4 E4B y Qwen3.5 9B (y opcional GPT-OSS 20B) con el Ollama del clúster (~/estudio1_ollama, 0.40.14).
# ANTES: comprobar que Ollama tiene los modelos (ollama list) y qué etiqueta usa cada uno; ajustar MODELOS.
set -uo pipefail
cd "$SLURM_SUBMIT_DIR"; source ./config.sh
PROMPT=${PROMPT:-v1}; SUF=""; [ "$PROMPT" != "v1" ] && SUF="_$PROMPT"   # PROMPT=v2 sbatch ... = prueba de sensibilidad
LIMITE=${LIMITE:-}; DATOS=datos/muestra_test_ua.jsonl
MODELOS=${MODELOS:-"gemma4:e4b qwen3.5:9b"}      # gemma4:e4b ya estaba; qwen3.5:9b se descarga con 0_descargar_modelos_ollama.slurm
OLLAMA_BIN=${OLLAMA_BIN:-$HOME/estudio1_ollama/ollama/bin/ollama}
export OLLAMA_MODELS=$HOME/estudio1_ollama/models
OUT="$E4/resultados/job-$SLURM_JOB_ID"; mkdir -p "$OUT"; cp -r datos *.py "$OUT"/; cd "$OUT"
export OLLAMA_HOST=127.0.0.1:11435
"$OLLAMA_BIN" serve > server_ollama.log 2>&1 & PID=$!; sleep 15
LISTA=$("$OLLAMA_BIN" list 2>&1)   # guardar antes: con pipefail, grep -q + ollama list da falso error (SIGPIPE)
for m in $MODELOS; do
  grep -q "^${m} " <<< "$LISTA" || { echo "Ollama no tiene $m"; echo "$LISTA"; continue; }
  "$BASE/env/bin/python" 2_corregir.py "$DATOS" --modelo "$m" --api ollama --url http://127.0.0.1:11435 \
      --max-tokens 1500 --prompt "$PROMPT" --etiqueta "${m}${SUF}" ${LIMITE:+--limite $LIMITE} --salida "resultados/${m//[:.]/-}${SUF}.jsonl"
done
kill $PID; tar czf "$E4/resultados/job-$SLURM_JOB_ID.tgz" -C "$E4/resultados" "job-$SLURM_JOB_ID"; echo "Resultados: $E4/resultados/job-$SLURM_JOB_ID.tgz"
