"""Multiplicadores de frete por região."""
MULTIPLICADOR = {"SUL": 1.00, "SUDESTE": 1.00, "CENTRO-OESTE": 1.5, "NORTE": 1.30, "NORDESTE": 1.30}


def multiplicador(regiao):
    return MULTIPLICADOR[regiao]
