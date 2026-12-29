#!/bin/bash
# uso: run_conjunto.sh <ferramenta: little|itsy> <tarefa> <execucao>
S=/tmp/claude-0/s/444643501150/scratchpad
C=$S/synth/conjunto
MODEL=hf.co/bartowski/FrogNano-4B-2609-GGUF:Q4_K_M
TOOL=$1; T=$2; R=$3
W=$S/synth/runs/${TOOL}_${T}_r${R}
rm -rf "$W"; mkdir -p "$(dirname "$W")"; cp -r "$C/$T" "$W"; cd "$W" || exit 1
PROMPT="$(cat TAREFA.txt)"
START=$(date +%s)
if [ "$TOOL" = little ]; then
  OLLAMA_HOST=http://127.0.0.1:11434 timeout 1500 node "$S/little-coder/node_modules/little-coder/bin/little-coder.mjs" --model ollama/$MODEL -p "$PROMPT" < /dev/null > "$W/_saida.txt" 2>&1
else
  timeout 1500 "$S/itsy-root/bin/itsy" --provider ollama --endpoint http://127.0.0.1:11434/v1 --model $MODEL --auto-approve -p "$PROMPT" < /dev/null > "$W/_saida.txt" 2>&1
fi
EXIT=$?
SEG=$(( $(date +%s) - START ))
VIS=$(python3 -m pytest -q 2>&1 | tail -1)
OCU=$(PROJETO_DIR=$W python3 -m pytest -q "$C/ocultos/test_${T%%_*}.py" 2>&1 | tail -1)
echo "$TOOL,$T,r$R,exit=$EXIT,seg=$SEG,visiveis=[$VIS],ocultos=[$OCU]" | tee -a "$S/synth/resultados_conjunto.csv"
