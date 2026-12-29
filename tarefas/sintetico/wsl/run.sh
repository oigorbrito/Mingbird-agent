#!/bin/bash
# Executa UMA tentativa: run.sh <little|itsy> <tarefa> <repeticao>
# Espera a pasta da tarefa em $SYNTH/<tarefa> e os testes ocultos em $SYNTH/ocultos.
# Sempre grava uma linha em $SYNTH/resultados.csv, inclusive quando a ferramenta falha.
set -u
SYNTH=${SYNTH:-$HOME/synth}
OLLAMA_URL=${OLLAMA_URL:-http://127.0.0.1:11434}
MODEL=${MODEL:-hf.co/bartowski/FrogNano-4B-2609-GGUF:Q4_K_M}
LC=${LC:-$SYNTH/lc/node_modules/.bin/little-coder}
TOOL=$1; T=$2; R=$3

if [ ! -d "$SYNTH/$T" ]; then
  echo "ERRO: tarefa $SYNTH/$T nao existe. Rode o passo de copia." >&2
  exit 2
fi

W=$SYNTH/runs/${TOOL}_${T}_r${R}
rm -rf "$W"; mkdir -p "$(dirname "$W")"; cp -r "$SYNTH/$T" "$W" || exit 2
cd "$W" || exit 2
PROMPT="$(cat TAREFA.txt)"
START=$(date +%s)

if [ "$TOOL" = little ]; then
  OLLAMA_HOST=$OLLAMA_URL timeout 1500 "$LC" --model "ollama/$MODEL" -p "$PROMPT" < /dev/null > "$W/_saida.txt" 2>&1
else
  timeout 1500 itsy --provider ollama --endpoint "$OLLAMA_URL/v1" --model "$MODEL" --auto-approve -p "$PROMPT" < /dev/null > "$W/_saida.txt" 2>&1
fi
EXIT=$?
SEG=$(( $(date +%s) - START ))

VIS=$(python3 -m pytest -q 2>&1 | tail -n 1)
OCU=$(PROJETO_DIR=$W python3 -m pytest -q "$SYNTH/ocultos/test_${T%%_*}.py" 2>&1 | tail -n 1)
echo "$TOOL,$T,r$R,exit=$EXIT,seg=$SEG,visiveis=[$VIS],ocultos=[$OCU]" | tee -a "$SYNTH/resultados.csv"
