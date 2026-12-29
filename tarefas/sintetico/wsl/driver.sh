#!/bin/bash
# Bateria completa: 3 tarefas x 2 ferramentas x 3 repeticoes = 18 linhas.
# Pula o que ja esta no resultados.csv. Para se o Ollama cair.
# Escreve DONE somente se as 18 linhas existirem.
SYNTH=${SYNTH:-$HOME/synth}
OLLAMA_URL=${OLLAMA_URL:-http://127.0.0.1:11434}
CSV=$SYNTH/resultados.csv
HERE=$(cd "$(dirname "$0")" && pwd)
RUN=$SYNTH/run.sh
[ -f "$RUN" ] || RUN=$HERE/run.sh
touch "$CSV"

for R in 1 2 3; do
  for T in t1_media t2_datas t3_fila; do
    for TOOL in little itsy; do
      if grep -q "^$TOOL,$T,r$R," "$CSV"; then continue; fi
      if ! curl -s -m 5 "$OLLAMA_URL/api/version" >/dev/null; then
        echo "Ollama fora do ar em $OLLAMA_URL. Reinicie o Ollama e rode o driver de novo." >&2
        exit 1
      fi
      bash "$RUN" "$TOOL" "$T" "$R" >/dev/null 2>&1
    done
  done
done

ROWS=$(grep -cE '^(little|itsy),(t1_media|t2_datas|t3_fila),r[123],' "$CSV")
if [ "$ROWS" -eq 18 ]; then
  grep -q "^DONE$" "$CSV" || echo DONE >> "$CSV"
  echo "Bateria completa: 18 linhas."
else
  echo "Incompleto: $ROWS de 18 linhas. Nao marcado como DONE." >&2
  exit 1
fi
