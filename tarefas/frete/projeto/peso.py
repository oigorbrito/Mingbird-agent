"""Frete base por faixa de peso."""


def frete_base(kg):
    if kg < 1:
        return 10.0
    if kg <= 5:
        return 18.0
    return 18.0 + 4.0 * int(kg - 5)
