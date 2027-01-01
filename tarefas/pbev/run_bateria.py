"""Bateria PBEV (pagina 1): modelo recebe o bloco de texto da categoria e extrai a linha.

Uso: python run_bateria.py <modelo> <saida.csv> [--reps 3] [--limite N] [--url http://127.0.0.1:11434]
Retomavel: pula (modelo, repeticao, caso) ja gravados no CSV.
Campos dados no prompt: category, make, model, variant, motor (identificam a linha).
Campos medidos de verdade: propulsion_type e transmission. Os 7 campos tambem sao pontuados.
"""
import argparse, csv, json, os, time, urllib.request, re

CAMPOS = ["category", "make", "model", "variant", "motor", "propulsion_type", "transmission"]
IDENT = ["category", "make", "model", "variant", "motor"]

def norm(v):
    return re.sub(r"\s+", " ", str(v)).strip()

def prompt(caso):
    bloco = "\n".join(caso["bloco"])
    ident = caso["identificadores"]
    ident_txt = "\n".join(f"- {k}: {ident[k]}" for k in IDENT)
    return (
        "Abaixo estao linhas de uma tabela de veiculos do PBE Veicular (Inmetro), em texto extraido do PDF. "
        "Cada linha traz categoria, marca, modelo, versao, motor, tipo de propulsao e transmissao, seguidos de colunas numericas.\n\n"
        f"TABELA:\n{bloco}\n\n"
        "Encontre a UNICA linha que corresponde a:\n"
        f"{ident_txt}\n\n"
        "Responda somente com um objeto JSON com as chaves: "
        "category, make, model, variant, motor, propulsion_type, transmission. "
        "Copie os valores exatamente como aparecem na linha."
    )

def chamar(url, modelo, texto, seed, pensar=False):
    corpo = {
        "model": modelo,
        "messages": [{"role": "user", "content": texto}],
        "format": "json",
        "stream": False,
        "think": pensar,
        "options": {"temperature": 0.3, "seed": seed, "num_ctx": 8192, "num_predict": 1024},
    }
    req = urllib.request.Request(f"{url}/api/chat", data=json.dumps(corpo).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=1800) as r:
        resp = json.loads(r.read())
    if resp.get("done_reason") == "length" and not resp["message"]["content"].strip():
        raise RuntimeError("LIMITE_DE_TOKENS_SEM_RESPOSTA")
    return resp["message"]["content"]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("modelo"); ap.add_argument("saida")
    ap.add_argument("--reps", type=int, default=3)
    ap.add_argument("--limite", type=int, default=0)
    ap.add_argument("--url", default=os.environ.get("OLLAMA_HOST", "http://127.0.0.1:11434"))
    ap.add_argument("--pensar", action="store_true", help="liga o raciocinio (padrao: desligado para todos os modelos)")
    a = ap.parse_args()
    casos = [json.loads(l) for l in open(os.path.join(os.path.dirname(__file__), "casos.jsonl"), encoding="utf-8")]
    if a.limite:
        casos = casos[: a.limite]
    feitos = set()
    if os.path.exists(a.saida):
        with open(a.saida, encoding="utf-8") as f:
            for r in csv.DictReader(f):
                feitos.add((r["modelo"], r["rep"], r["caso"]))
    novo = not os.path.exists(a.saida)
    with open(a.saida, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if novo:
            w.writerow(["modelo", "rep", "caso", "json_ok", "acertos_7", "linha_exata",
                        "acerto_propulsao", "acerto_transmissao", "segundos", "erro"])
        for rep in range(1, a.reps + 1):
            for caso in casos:
                if (a.modelo, str(rep), caso["id"]) in feitos:
                    continue
                t0 = time.time(); erro = ""; json_ok = 0; acertos = 0
                ok_prop = ok_trans = 0
                try:
                    saida = chamar(a.url, a.modelo, prompt(caso), seed=rep, pensar=a.pensar)
                    obj = json.loads(saida)
                    json_ok = 1
                    exp = caso["expected"]
                    acertos = sum(norm(obj.get(k, "")) == norm(exp[k]) for k in CAMPOS)
                    ok_prop = int(norm(obj.get("propulsion_type", "")) == norm(exp["propulsion_type"]))
                    ok_trans = int(norm(obj.get("transmission", "")) == norm(exp["transmission"]))
                except Exception as e:
                    erro = type(e).__name__ + ": " + str(e)[:120]
                seg = round(time.time() - t0, 1)
                w.writerow([a.modelo, rep, caso["id"], json_ok, acertos, int(acertos == 7),
                            ok_prop, ok_trans, seg, erro])
                f.flush()
                print(a.modelo, rep, caso["id"][:40], "json" if json_ok else "SEM JSON", f"{acertos}/7", f"{seg}s", flush=True)

if __name__ == "__main__":
    main()
