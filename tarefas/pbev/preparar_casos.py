"""Gera casos de entrada a partir do PDF Inmetro (pagina 1) e do gabarito.

Texto: palavras agrupadas por linha vertical (pdfplumber). Cada caso recebe o bloco
inteiro da categoria da linha-alvo e pede os 7 campos da linha indicada.
Uso: python preparar_casos.py <pdf> <gabarito.json> <saida.jsonl>
"""
import json, sys
import pdfplumber

PDF, GOLD, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
CATS = ["Sub Compacto", "Compacto", "Médio"]

with pdfplumber.open(PDF) as pdf:
    pg = pdf.pages[0]
    groups = {}
    for w in pg.extract_words():
        groups.setdefault(round(w["top"] / 3), []).append(w)
    lines = []
    for k in sorted(groups):
        ws = sorted(groups[k], key=lambda w: w["x0"])
        lines.append(" ".join(w["text"] for w in ws))

def bloco(cat):
    out = []
    for ln in lines:
        for c in CATS:
            if ln.startswith(c + " ") and c == cat:
                out.append(ln)
    # "Compacto " nao pega "Sub Compacto" porque a linha comeca com "Sub".
    return out

gold = json.load(open(GOLD, encoding="utf-8"))
with open(OUT, "w", encoding="utf-8") as f:
    for case in gold["cases"]:
        exp = case["expected"]
        rows = bloco(exp["category"])
        chave = f'{exp["category"]} {exp["make"]} {exp["model"]} {exp["variant"]} {exp["motor"]} {exp["propulsion_type"]}'
        alvo = [r for r in rows if r.startswith(chave)]
        if len(alvo) != 1:
            raise SystemExit(f"linha-alvo nao unica ({len(alvo)}): {case['id']}")
        f.write(json.dumps({"id": case["id"], "category": exp["category"], "bloco": rows,
                            "identificadores": {k: exp[k] for k in ["category","make","model","variant","motor"]},
                            "expected": exp}, ensure_ascii=False) + "\n")
print("casos escritos:", len(gold["cases"]), "->", OUT)
