import pytest

from frete import calcular_frete
from peso import frete_base
from tabela import multiplicador


def test_faixa_ate_1kg_custa_10():
    assert frete_base(0.5) == 10.0


def test_faixa_media_custa_18():
    assert frete_base(3) == 18.0


def test_pesado_7kg_custa_26():
    assert frete_base(7) == 26.0


def test_multiplicador_norte():
    assert multiplicador("NORTE") == pytest.approx(1.3)


def test_frete_gratis_acima_de_300():
    assert calcular_frete(350, 2, "SUL")["frete"] == 0.0


def test_cupom_bemvindo_10_por_cento():
    r = calcular_frete(100, 1, "SUL", cupom="BEMVINDO")
    assert r["total"] == 100.0


def test_peso_zero_levanta_erro():
    with pytest.raises(ValueError):
        calcular_frete(50, 0, "SUL")


def test_cupom_invalido_levanta_erro():
    with pytest.raises(ValueError):
        calcular_frete(50, 1, "SUL", cupom="FAKE")
