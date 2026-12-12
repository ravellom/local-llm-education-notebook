#!/bin/bash
#SBATCH --job-name=e4-inkling
#SBATCH --output=%x-%j.out
#SBATCH --partition=main
#SBATCH --gres=gpu:a100:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=48G
#SBATCH --time=06:00:00
# Inkling 2 Mini SOLO razonando + esquema JSON (en el job 14866 sin razonar entra en bucle).
# Primera pasada de prueba: LIMITE=20 sbatch 2_ronda_inkling.slurm
set -uo pipefail
cd "$SLURM_SUBMIT_DIR"; source ./config.sh
module load "$MODULO_CUDA"; export OMP_NUM_THREADS=8
LIMITE=${LIMITE:-}; DATOS=datos/muestra_test_ua.jsonl
GPU=$(nvidia-smi --query-gpu=name --format=csv,noheader | head -1)
[[ "$GPU" == *A100* ]] || { echo "ABORTO: la GPU no es una A100"; exit 1; }
OUT="$E4/resultados/job-$SLURM_JOB_ID"; mkdir -p "$OUT"; cp -r datos *.py "$OUT"/; cd "$OUT"
for q in $CUANTIZACIONES; do
  GGUF=$(find "$BASE/modelos" -maxdepth 1 -name "Inkling-2-Mini-${q}.gguf" | head -1)
  [ -z "$GGUF" ] && { echo "No encuentro $q"; continue; }
  "$BASE/llama.cpp/build/bin/llama-server" -m "$GGUF" -c "$CTX" -ngl 99 -np 1 --port 8080 > "server_$q.log" 2>&1 & PID=$!
  for i in $(seq 1 120); do curl -sf http://127.0.0.1:8080/health >/dev/null && break; sleep 5; done
  "$BASE/env/bin/python" 2_corregir.py "$DATOS" --modelo "inkling-2-mini-${q,,}-razona" --api openai \
      --formato esquema --max-tokens 12000 ${LIMITE:+--limite $LIMITE}
  kill $PID; wait $PID 2>/dev/null
done
tar czf "$E4/resultados/job-$SLURM_JOB_ID.tgz" -C "$E4/resultados" "job-$SLURM_JOB_ID"; echo "Resultados: $E4/resultados/job-$SLURM_JOB_ID.tgz"
