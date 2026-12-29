# Resultados da bateria de modelos locais

Hardware: GPU NVIDIA GTX 1650 (4 GB VRAM), 16 GB RAM, Windows. Agente: `ollama_agent.py`.
Tempos são aproximados e variam bastante entre execuções.

## Probe de chamadas de ferramenta (6 tarefas)

| Modelo | Válidas | Observação |
|---|---|---|
| qwen3.5:4b | 18/18 (3 execuções) | Ollama |
| qwen3.5:9b-q4_K_M | 6/6 | Ollama |
| qwen2.5-coder:7b | 6/6 | chamadas vêm como JSON no texto; o agente lê esse formato |
| lfm2.5-2.6b (Q4_K_M) | 6/6 | ~66 tok/s |
| ministral-3:3b | 6/6 | |
| nemotron-3-nano:4b | 5/6 | falhou na finalização |
| phi4-mini:3.8b | 0/6 | repete a definição da ferramenta em vez de chamá-la |
| FrogNano-4B-2609 Q4_K_M | 6/6 (Ollama, execução na máquina do usuário) | ~9 tok/s; na nuvem por llama-cpp, 5/6 |

## Tarefa de pedidos (7 visíveis, 4 ocultos)

| Modelo | Execução | Visíveis | Ocultos | Tempo aprox. |
|---|---|---|---|---|
| qwen3.5:9b-q4_K_M | 1 | 7/7 | 4/4 | ~75 min |
| qwen3.5:9b-q4_K_M | r1 | 7/7 | 4/4 | ~44 min |
| qwen3.5:9b-q4_K_M | r2 | 7/7 | 4/4 | ~29 min |
| qwen3.5:4b | 1 | 7/7 | 3/4 | ~40 min |
| qwen3.5:4b | r1 | 7/7 | 3/4 | ~15 min |
| qwen3.5:4b | r2 | 7/7 | 3/4 | ~41 min |
| qwen2.5-coder:7b | r1 | 5/7 | 3/4 | ~10 min |
| lfm2.5-2.6b | r1 | 5/7 | 3/4 | ~29 min |
| ministral-3:3b | r1 | 2/7 | 0/4 | ~43 min |
| FrogNano-4B-2609 Q4_K_M | r1 | 7/7 | 4/4 | ~16 min (994 s) |
| FrogNano-4B-2609 Q4_K_M | r2 | 7/7 | 4/4 | ~33 min (1971 s) |
| FrogNano-4B-2609 Q4_K_M | r3 | 7/7 | 4/4 | ~18 min (1098 s) |

## Tarefa de reservas (10 visíveis, 4 ocultos)

| Modelo | Execução | Visíveis | Ocultos | Falhas ocultas |
|---|---|---|---|---|
| qwen3.5:4b | 1 | 10/10 | 4/4 | — |
| qwen3.5:4b | r2 | 10/10 | 1/4 | 2h, 4h e um terceiro |
| qwen3.5:4b | r3 | 10/10 | 1/4 | 2h, 4h e um terceiro |
| qwen3.5:9b-q4_K_M | 1 | 10/10 | 2/4 | 24h, 2h |
| qwen3.5:9b-q4_K_M | r2 | 10/10 | 3/4 | 2h |
| qwen3.5:9b-q4_K_M | r3 | 10/10 | 2/4 | 24h, 2h |
| FrogNano-4B-2609 Q4_K_M | r1 | 10/10 | 4/4 | ~27 min (1640 s) |
| FrogNano-4B-2609 Q4_K_M | r2 | 10/10 | 4/4 | ~32 min (1894 s) |
| FrogNano-4B-2609 Q4_K_M | r3 | 10/10 | 4/4 | ~26 min (1555 s) |
| Aider, outros | — | pendente | pendente | — |

## Tarefa de frete (8 visíveis, 5 ocultos)

| Modelo | Execução | Visíveis | Ocultos | Tempo aprox. |
|---|---|---|---|---|
| FrogNano-4B-2609 Q4_K_M | r1 | 8/8 | 3/5 | ~24 min (1411 s) |
| FrogNano-4B-2609 Q4_K_M | r2 | 8/8 | 5/5 | ~27 min (1635 s) |
| FrogNano-4B-2609 Q4_K_M | r3 | 8/8 | 3/5 | ~23 min (1402 s) |

Nas rodadas 1 e 3, as duas falhas ocultas (CENTRO-OESTE e arredondamento) são de **tipo**: o código devolve `Decimal` no lugar de `float`, e os valores estão corretos (verificado nas duas). Na rodada 2, o tipo saiu certo e os 5 ocultos passaram. Os valores estão corretos (CENTRO-OESTE: frete 20,70; arredondamento: subtotal 0,13, total 10,13). Isso é uma diferença de interface e deve ser registrado separado de erro de regra.

## Pendências

- FrogNano na tarefa de pedidos: 3 de 3 execuções completas, com hash dos testes igual ao original. Na nuvem, o servidor llama-cpp responde 500 após a primeira chamada de ferramenta, então esse caminho não vale.
- Aider na tarefa de pedidos e de reservas.
- Aider com `qwen3.5:9b-q4_K_M` nas tarefas de pedidos e reservas. Sem loop de testes próprio, então mede o harness inteiro.
- Bateria de reservas para os candidatos novos.
- Execuções com `AGENT_TEMP=0`, para verificar se a variação entre execuções cai.

## mini-swe-agent 2.4.6 com FrogNano (Ollama, Windows) — inválido por ambiente

Três tentativas na tarefa de pedidos. Nenhuma avalia o modelo.

- **Tentativa com conexão recusada (WinError 10061):** Ollama parado. Não conta.
- **Tentativa com erro 500 do Ollama:** o modelo fez uma correção no carrinho (acúmulo de quantidade), depois o servidor recusou uma chamada `bash` com JSON incompleto (`unexpected end of JSON input`). Resultado parcial em `D:\projetos\pedidos_mini`: visíveis 6/7, ocultos 1/4.
- **Tentativa de 18 passos (nova):** o agente não leu `RULES.md` nem `tests/`. Causas observadas na saída:
  - O shell é cmd.exe, não bash. Mensagens "'head' não é reconhecido como um comando interno..." e "'cat' não é reconhecido..." mostram isso. `find` chamou o `find.exe` do Windows ("Acesso negado").
  - Comandos multilinha com `python3 -c "..."` são cortados no primeiro `\n` pelo cmd.exe. Saem vazios com código 0, e o modelo leu isso como arquivo vazio.
  - `python3` funciona em uma linha (o modelo listou o diretório e o cwd corretamente).
  - Heredoc (`<<EOF`) não existe no cmd.exe.
  - No passo 18, o modelo executou `python3` sem argumentos, que abre um REPL interativo.

**Conclusão:** o mini-swe-agent, na configuração atual, não roda de forma confiável no Windows nativo, porque o template pede bash e o executor usa cmd.exe. A falha vem do ambiente e do harness, não da capacidade do FrogNano. O erro 500 do Ollama com JSON de chamada incompleto é um problema separado, que aparece no mesmo caminho de chamada estruturada.

**Corrida no WSL2 (Ubuntu, bash real, mini 2.4.6, FrogNano Q4_K_M via Ollama 0.40.22 no Windows, modo espelhado):**
- O ambiente ficou válido: o shell é bash, o pytest funciona no venv e a base dá 2 falhas e 5 passando, igual ao Windows.
- O agente leu o `RULES.md` e o código, mas na etapa de edição deixou `carrinho.py` pior: `add()` passou a fazer `self.itens[sku] += qtd` sem inicializar a chave, com `KeyError` em todo SKU novo. Resultado no pytest visível: 5 falhas e 2 passando.
- O Ollama voltou a retornar 500 (`invalid tool call arguments for "bash": unexpected end of JSON input`) e o `mini` entrou em loop de retentativas. A corrida foi interrompida.

**Decisão (2026-12-15):** o mini-swe-agent 2.4.6 não é viável com o FrogNano Q4_K_M via Ollama. Foram três tentativas: Windows com Ollama parado (não conta), Windows com erro 500 e 18 passos sem leitura (ambiente cmd.exe), e WSL com erro 500 e edição que quebrou o código. O erro 500 aparece no caminho de chamada estruturada, então o problema está na combinação de servidor e modelo, não no shell.

**Harness adotado para o FrogNano neste PC: Mingbird.** Evidência: pedidos 3 de 3 execuções completas; reservas 3 de 3 execuções completas; frete 2 de 3 (a terceira falhou só por tipo, `Decimal`, com valores corretos).

O roteiro `tarefas/WSL_MINI_SWE.md` fica como registro do procedimento, sem recomendação de uso.

## nano-harness (TroyJLorents-GH, ~970 linhas, 3 ferramentas) + FrogNano Q4_K_M via Ollama — tarefa pedidos (WSL2)

Configuração: `nano run "<task>" --base-url http://127.0.0.1:11434/v1 --model hf.co/bartowski/FrogNano-4B-2609-GGUF:Q4_K_M --max-iterations 30`, cópia limpa de `tarefas/pedidos/projeto` por execução, Ollama 0.40.22 no Windows, modo espelhado. Testes visíveis: 7 casos. Ocultos: 4 casos (`testes_ocultos/test_oculto.py`).

| Execução | Visíveis | Ocultos | Parada | Erro |
|---|---|---|---|---|
| r1 | 7/7 | 3/4 | `error` após 11 iterações | `model returned 3 consecutive empty turns` |
| r2 | 6/7 | 1/4 | `error` após 7 iterações | `500 llama-server returned invalid tool call arguments for "edit_file": unexpected end of JSON input` |

- r1: corrigiu `add()` (soma quantidades) e o desconto (`>=`). Falha oculta: `test_arredondamento_comercial_meio_sobe` (0,125 deve virar 0,13; `pedido.py` continuou com `round()`, que dá 0,12). A regra 5 do `RULES.md` não foi aplicada, mesmo com `pedido.py` lido.
- r2: corrigiu só `add()`. `desconto.py` ficou com `>` e falharam 3 dos 4 ocultos. O erro de JSON na chamada de `edit_file` interrompeu a execução.
- Padrão: as duas execuções terminaram em erro de parada, não em conclusão verificada. Ambas usaram o mesmo caminho de chamada estruturada de ferramenta que já tinha falhado com o mini-swe-agent.
- Comparação: Mingbird, pedidos 3/3 execuções completas (ver registro acima). Com 2 execuções, nano-harness não atinge esse nível nas condições testadas. Ainda falta a r3 para completar o protocolo.

**r3 (mesma configuração):** visíveis 7/7 (aprovados já na iteração 6); ocultos 3/4, falhou `test_arredondamento_comercial_meio_sobe` (0,12 em vez de 0,13, `round()` mantido em `pedido.py`). Parada: `error` após 8 iterações, `InternalServerError 500`, `Jinja Exception: No user query found in messages` (in=21396).

**Resumo das três execuções do nano-harness (pedidos):**

| Execução | Visíveis | Ocultos | Parada |
|---|---|---|---|
| r1 | 7/7 | 3/4 | erro: 3 turnos vazios |
| r2 | 6/7 | 1/4 | erro 500: JSON inválido em `edit_file` |
| r3 | 7/7 | 3/4 | erro 500: template Jinja sem consulta do usuário |

- Nas três, a parada foi por erro, não por conclusão verificada.
- A regra de arredondamento comercial (regra 5) falhou nas r1 e r3 e nem chegou a ser tratada na r2.
- Padrão observado, ainda hipótese: todas as paradas ocorreram entre a 7ª e a 11ª iteração, com o contexto crescendo a cada passo (in de ~17k a ~35k). Não isolamos a causa.

## Comparação fechada — tarefa de pedidos, FrogNano Q4_K_M via Ollama (mesmos testes ocultos)

| Harness | Execução | Visíveis | Ocultos | Situação |
|---|---|---|---|---|
| Mingbird | r1 | 7/7 | 4/4 | completa (994 s) |
| Mingbird | r2 | 7/7 | 4/4 | completa (1971 s) |
| Mingbird | r3 | 7/7 | 4/4 | completa (1098 s) |
| nano-harness | r1 | 7/7 | 3/4 | erro: 3 turnos vazios |
| nano-harness | r2 | 6/7 | 1/4 | erro 500: JSON inválido em `edit_file` |
| nano-harness | r3 | 7/7 | 3/4 | erro 500: template sem consulta |

- Mingbird: 3/3 execuções completas, com a regra de arredondamento aplicada em todas (4/4 ocultos). Registro de hash dos testes igual ao original.
- nano-harness: 0/3 execuções completas. A regra 5 falhou em r1 e r3; em r2 nem foi alcançada.
- Limites: 3 execuções por harness, só na tarefa de pedidos. Não verifiquei se a configuração de contexto e temperatura do Mingbird é idêntica à do nano-harness. Reservas e frete não foram testados com o nano-harness.
- Conclusão nesta condição: o Mingbird foi superior ao nano-harness para o FrogNano neste PC. A diferença vem das paradas por erro do nano-harness, não só de qualidade de código.

## Conjunto sintético — little-coder 1.21.0 e itsy 0.2.17 com FrogNano Q4_K_M via Ollama (sandbox, CPU)

Material: `tarefas/sintetico/` (3 tarefas com `TAREFA.txt`, código inicial com defeito, testes visíveis e `ocultos/`), executor `tarefas/sintetico/run_conjunto.sh`, dados brutos em `tarefas/sintetico/resultados.csv`.

Configuração: Ollama 0.40.25 em CPU (4 núcleos, 15 GB), `OLLAMA_CONTEXT_LENGTH=16384` (com o padrão de 4096 o little-coder falha na primeira chamada, prompt de ~5,3k tokens), tempo limite de 1500 s por execução, 3 execuções por célula.

Critério de sucesso: saída normal (exit 0) e todos os testes visíveis e ocultos aprovados.

| Ferramenta | Sucesso | Timeout | Saiu normal com ocultos falhando | Mediana |
|---|---|---|---|---|
| little-coder | 6/9 | 2 (t3_fila r1 e r3, ambas com os testes já aprovados) | 1 (t1_media r2) | 1373 s |
| itsy | 7/9 | 1 (t3_fila r1, com 2 de 3 visíveis falhando) | 1 (t1_media r2) | 251 s |

Por tarefa:
- t1_media (arredondamento comercial e lista vazia): 5/6 execuções aprovadas nas duas ferramentas. A falha nas duas, na r2, foi a mesma: a regra "a metade sobe" não foi aplicada, e o agente terminou normalmente. É o mesmo defeito observado com o FrogNano na tarefa de pedidos.
- t2_datas (validação de data e ano bissexto): 3/3 nas duas ferramentas.
- t3_fila (prioridade com desempate FIFO): little-coder 1/3, itsy 2/3. Os dois timeouts do little-coder deixaram os testes aprovados mas não concluíram dentro do limite; o timeout do itsy veio com a tarefa ainda incorreta.

Leitura cuidadosa:
- A diferença total (6/9 contra 7/9) é pequena para 9 execuções por ferramenta, e não justifica afirmar superioridade de uma sobre a outra.
- O tempo é bem diferente: a mediana do little-coder é cerca de cinco vezes a do itsy. Isso pesa para uso em máquina fraca.
- Os dois timeouts do little-coder são de conclusão, não de correção: o código passou nos testes.
- Tarefas triviais e CPU no sandbox: estes resultados não substituem os testes na máquina do usuário.

Observações de ambiente:
- O Ollama do sandbox caiu duas vezes durante a bateria. O driver de retomada refez a execução interrompida e pulou as que já tinham linha no CSV.
- Na primeira tentativa do itsy, a falha de conexão veio do servidor parado, não do harness.
