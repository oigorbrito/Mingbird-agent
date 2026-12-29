#!/bin/bash
# Verifica o ambiente antes da bateria. Nao roda nenhuma tarefa.
SYNTH=${SYNTH:-$HOME/synth}
OLLAMA_URL=${OLLAMA_URL:-http://127.0.0.1:11434}
LC=${LC:-$SYNTH/lc/node_modules/.bin/little-coder}
FAIL=0
ok()   { echo "OK    $1"; }
falha(){ echo "FALTA $1"; FAIL=1; }

for T in t1_media t2_datas t3_fila; do
  [ -d "$SYNTH/$T" ] && ok "tarefa $T" || falha "tarefa $T em $SYNTH"
done
[ -f "$SYNTH/ocultos/test_t1.py" ] && [ -f "$SYNTH/ocultos/test_t2.py" ] && [ -f "$SYNTH/ocultos/test_t3.py" ] && ok "testes ocultos" || falha "testes ocultos em $SYNTH/ocultos"
[ -f "$SYNTH/run.sh" ] && ok "run.sh" || falha "run.sh em $SYNTH (copie de tarefas/sintetico/wsl)"
[ -f "$SYNTH/driver.sh" ] && ok "driver.sh" || falha "driver.sh em $SYNTH"
command -v python3 >/dev/null && python3 -m pytest --version >/dev/null 2>&1 && ok "pytest" || falha "pytest (pip install pytest no venv)"
command -v node >/dev/null && ok "node $(node -v)" || falha "node"
[ -x "$LC" ] && ok "little-coder ($LC)" || falha "little-coder em $LC"
command -v itsy >/dev/null && ok "itsy $(itsy --version 2>/dev/null)" || falha "itsy no PATH"
if curl -s -m 5 "$OLLAMA_URL/api/version" >/dev/null; then
  ok "ollama $(curl -s -m 5 "$OLLAMA_URL/api/version")"
  curl -s -m 5 "$OLLAMA_URL/api/tags" | grep -q "FrogNano-4B-2609" && ok "modelo FrogNano" || falha "modelo FrogNano no Ollama"
else
  falha "ollama em $OLLAMA_URL"
fi
exit $FAIL
