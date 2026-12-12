#!/bin/bash
#SBATCH --job-name=e4-pull
#SBATCH --output=%x-%j.out
#SBATCH --partition=main
#SBATCH --cpus-per-task=2
#SBATCH --mem=8G
#SBATCH --time=00:30:00
# Descarga modelos en el Ollama del clúster (como los serve_pull del Estudio 1). Sin GPU.
set -uo pipefail
export OLLAMA_MODELS=$HOME/estudio1_ollama/models
export OLLAMA_HOST=127.0.0.1:34238
OL=$HOME/estudio1_ollama/ollama/bin/ollama
"$OL" serve > serve_pull_e4_$SLURM_JOB_ID.log 2>&1 & PID=$!
for i in $(seq 1 30); do "$OL" list >/dev/null 2>&1 && break; sleep 2; done
"$OL" --version
for m in ${MODELOS_PULL:-qwen3.5:9b}; do echo "== pull $m"; "$OL" pull "$m"; done
echo "== list"; "$OL" list
kill $PID
