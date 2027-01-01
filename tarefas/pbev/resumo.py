"""Resume os CSVs da bateria PBEV. Uso: python resumo.py <pasta_ou_arquivos.csv ...>"""
import csv, glob, os, sys, statistics as st
from collections import defaultdict

arquivos = []
for a in sys.argv[1:]:
    arquivos += glob.glob(os.path.join(a, "*.csv")) if os.path.isdir(a) else [a]
dados = defaultdict(lambda: defaultdict(list))
for arq in arquivos:
    with open(arq, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            dados[r["modelo"]][r["rep"]].append(r)

print(f"{'modelo':34} {'rep':>3} {'casos':>5} {'json%':>6} {'7/7%':>6} {'prop%':>6} {'trans%':>6} {'media_s':>8}")
for modelo, reps in dados.items():
    for rep, linhas in sorted(reps.items()):
        n = len(linhas)
        pct = lambda k: 100 * sum(int(l[k]) for l in linhas) / n
        seg = st.mean(float(l["segundos"]) for l in linhas)
        print(f"{modelo[:34]:34} {rep:>3} {n:>5} {pct('json_ok'):6.1f} {pct('linha_exata'):6.1f} "
              f"{pct('acerto_propulsao'):6.1f} {pct('acerto_transmissao'):6.1f} {seg:8.1f}")
