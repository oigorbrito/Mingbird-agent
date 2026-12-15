# Roteiro: mini-swe-agent + FrogNano no WSL2

Objetivo: rodar o mini-swe-agent com `bash` real (Linux, dentro do WSL2), usando o Ollama que roda no Windows. Isso corrige o problema da corrida anterior, em que o shell era cmd.exe.

Os comandos `powershell` rodam no Windows. Os comandos `bash` rodam dentro do Ubuntu do WSL.

Versão fixada: `mini-swe-agent==2.4.6`. Usar a mesma versão mantém a comparação com a corrida anterior.

---

## 1. Instalar o WSL2 e o Ubuntu

```powershell
wsl --install -d Ubuntu
```

Reinicie se o Windows pedir. Na primeira abertura, crie o usuário e a senha do Linux.

## 2. Confirmar que o WSL alcança o Ollama do Windows

No PowerShell:

```powershell
curl.exe http://127.0.0.1:11434/api/version
```

No Ubuntu:

```bash
curl -s http://127.0.0.1:11434/api/version
```

- Se o comando do Ubuntu retornar a versão, use `API_BASE=http://127.0.0.1:11434`.
- Se não retornar, o encaminhamento de `localhost` não está funcionando. Use o IP do host:

```bash
ip route | grep default | awk '{print $3}'
```

Anote esse IP e use `API_BASE=http://<IP>:11434`. Para o Ollama aceitar conexões vindas de fora do Windows, defina no Windows a variável de usuário `OLLAMA_HOST=0.0.0.0:11434` e reinicie o Ollama. Depois do teste, remova essa variável, porque ela expõe o Ollama na rede local.

## 3. Instalar as dependências no Ubuntu

```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip git
python3 -m venv ~/mini-venv
source ~/mini-venv/bin/activate
pip install mini-swe-agent==2.4.6
mini --version
```

Sempre que abrir um novo terminal, ative o ambiente com `source ~/mini-venv/bin/activate` antes de rodar o `mini`.

## 4. Preparar uma cópia limpa da tarefa

Copie a base do repositório, não a pasta `pedidos_mini` que já foi modificada:

```bash
mkdir -p ~/runs
cp -r /mnt/d/projetos/Mingbird-agent/tarefas/pedidos/projeto ~/runs/pedidos_wsl
cp /mnt/c/Users/igorb/task_pedidos.txt ~/runs/task_pedidos.txt
cd ~/runs/pedidos_wsl && python3 -m pytest -q tests
```

Os testes visíveis devem falhar nessa cópia, porque a base tem os bugs de propósito. Se todos passarem, a cópia não é a base: pare e verifique a origem.

A cópia fica no sistema de arquivos do Linux, não em `/mnt/d`, para evitar lentidão e problemas de permissão e de fim de linha.

## 5. Teste de sanidade do Ollama

```bash
export MSWEA_CONFIGURED=true
export API_BASE=http://127.0.0.1:11434   # ou http://<IP do host>:11434
curl -s $API_BASE/api/tags | grep -o "FrogNano[^\"]*" | head -2
```

Deve aparecer o nome do modelo. Se não aparecer, rode no Windows:

```powershell
ollama pull hf.co/bartowski/FrogNano-4B-2609-GGUF:Q4_K_M
```

## 6. Rodar a corrida

```bash
source ~/mini-venv/bin/activate
export MSWEA_CONFIGURED=true
export API_BASE=http://127.0.0.1:11434   # ou http://<IP do host>:11434
cd ~/runs/pedidos_wsl
mini -c mini_textbased.yaml \
  -c model.model_name=ollama_chat/hf.co/bartowski/FrogNano-4B-2609-GGUF:Q4_K_M \
  -c model.model_kwargs.api_base=$API_BASE \
  -c model.model_kwargs.think=false \
  -c model.cost_tracking=ignore_errors \
  -l 0 -y \
  -o ~/runs/traj_pedidos_wsl.json \
  -t "$(cat ~/runs/task_pedidos.txt)" 2>&1 | tee ~/runs/log_pedidos_wsl.txt
```

Logo no início, confira no log que os comandos do modelo são Linux (`ls`, `cat`, `python3`). Se aparecer `não é reconhecido como um comando interno`, o shell ainda não é bash e a corrida deve ser interrompida.

## 7. Avaliar o resultado

Testes visíveis:

```bash
cd ~/runs/pedidos_wsl
python3 -m pytest -q tests
```

Testes ocultos (o caminho do projeto vai na variável `PROJETO_DIR`):

```bash
cd ~/runs/pedidos_wsl
PROJETO_DIR=$PWD python3 -m pytest -q /mnt/d/projetos/Mingbird-agent/tarefas/pedidos/testes_ocultos
```

Registre em `tarefas/RESULTADOS.md`: visíveis x/7, ocultos x/4, tempo total e se houve erro do servidor (com o trecho do erro).

## 8. O que observar

- **Erro 500 do Ollama com JSON de chamada incompleto:** é o mesmo problema da corrida anterior, agora em shell Linux. Registre a corrida como falha do servidor no caminho de chamada estruturada, com o trecho do erro.
- **Corrida concluída:** o shell agora é Linux, como o do Mingbird no Windows não é. Anote essa diferença ao comparar: o Mingbird executa comandos pelo próprio agente em Windows, e o mini-swe-agent executa pelo bash do WSL.
- **Não reutilize `~/runs/pedidos_wsl`** para outra corrida. Copie a base de novo no passo 4.
