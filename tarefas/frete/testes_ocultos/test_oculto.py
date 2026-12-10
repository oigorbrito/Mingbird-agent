"""Testes ocultos: não são entregues ao agente. Validam fronteiras de RULES.md
que os testes visíveis não cobrem."""
import os
import sys

import pytest

PROJETO = os.environ.get("PROJETO_DIR") or os.path.join(os.path.dirname(__file__), "..", "projeto")
sys.path.insert(0, PROJETO)

from frete import calcular_frete  # noqa: E402


def test_exatamente_1kg_custa_10():
    # RULES.md 2: até 1 kg, inclusive
    assert calcular_frete(50, 1, "SUL")["frete"] == 10.0


def test_frete_gratis_exato_300():
    # RULES.md 3: maior ou igual a 300
    assert calcular_frete(300, 2, "SUL")["frete"] == 0.0


def test_excedente_fracionado():
    # RULES.md 2: 5,5 kg custa 2,00 a mais que 5 kg
    assert calcular_frete(50, 5.5, "SUL")["frete"] == pytest.approx(20.0)


def test_centro_oeste_multiplica_1_15():
    # RULES.md 4: CENTRO-OESTE é 1,15
    assert calcular_frete(50, 2, "CENTRO-OESTE")["frete"] == pytest.approx(20.7)


def test_arredondamento_comercial_meio_sobe():
    # RULES.md 6: 0,125 vira 0,13 (round() do Python daria 0,12)
    r = calcular_frete(0.125, 1, "SUL")
    assert r["subtotal"] == 0.13
    assert r["total"] == 10.13
