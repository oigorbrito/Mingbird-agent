"""Cálculo do frete."""
from peso import frete_base
from tabela import multiplicador

CUPONS = {"BEMVINDO": 0.10}


def calcular_frete(subtotal, peso_kg, regiao, cupom=None):
    taxa = CUPONS.get(cupom, 0.0)
    subtotal_final = subtotal * (1 - taxa)
    frete = 0.0 if subtotal_final > 300 else frete_base(peso_kg) * multiplicador(regiao)
    total = round(subtotal_final + frete, 2)
    return {"subtotal": round(subtotal_final, 2), "frete": round(frete, 2), "total": total}
