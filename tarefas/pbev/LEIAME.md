# Bateria PBEV — extração de tabela do Inmetro (página 1)

Objetivo: medir quais modelos locais extraem corretamente a linha de uma tabela do PBE Veicular
a partir de texto extraído do PDF. Não é uma medida de código.

## Arquivos
- `gold_pagina1.json`: gabarito candidato, 51 linhas conferidas pelo usuário (lotes Sub Compacto, Compacto e Médio 1–2).
  Status `CANDIDATE_PENDING_OWNER_REVIEW`. Não está em `podium7/benchmarks`.
- `casos.jsonl`: 51 casos gerados do texto do PDF (bloco da categoria + identificadores da linha).
- `preparar_casos.py`: regenera `casos.jsonl` a partir do PDF (precisa de `pdfplumber`).
- `run_bateria.py`: roda um modelo, 3 repetições, grava CSV. Retomável.
- `resumo.py`: resume os CSVs.

## Decisões de método
- Raciocínio desligado para todos os modelos (`think: false`). Motivo: com raciocínio ligado, o FrogNano gastou 1024 tokens pensando e não respondeu.
- Identificam a linha no prompt: categoria, marca, modelo, versão, motor. Medidos de verdade: propulsão e transmissão.
- Temperatura 0,3, seed = número da repetição, saída em JSON.
- Pontuação: `json_ok`, `linha_exata` (7/7), `acerto_propulsao`, `acerto_transmissao`.

## Rodar no PC (WSL)
Antes, no Windows (PowerShell), baixe os modelos:
```powershell
ollama pull qwen3.5:4b
ollama pull gemma4:e4b
ollama pull ministral-3:8b
ollama pull granite4.2:8b
ollama pull lfm2.5:8b-a1b-q4_K_M
ollama pull qwen3.5:9b
```
No WSL:
```bash
cd /mnt/d/projetos/Mingbird-agent
git fetch origin claude/gracious-allen-xyjij3
rm -rf ~/pbev_src && mkdir -p ~/pbev_src
git archive FETCH_HEAD tarefas/pbev | tar -x -C ~/pbev_src
mkdir -p ~/pbev
for m in qwen3.5:4b gemma4:e4b ministral-3:8b granite4.2:8b lfm2.5:8b-a1b-q4_K_M qwen3.5:9b; do
  python3 ~/pbev_src/tarefas/pbev/run_bateria.py "$m" "$HOME/pbev/$(echo $m | tr ':/' '__').csv" --reps 3
done
python3 ~/pbev_src/tarefas/pbev/resumo.py ~/pbev
```
Cada modelo: 51 casos × 3 repetições = 153 chamadas. Ordem de grandeza: algumas horas no total.
Se um modelo não responder, o CSV grava o erro na coluna `erro`.
