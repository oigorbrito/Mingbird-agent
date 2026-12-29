import os, sys, pytest
sys.path.insert(0, os.environ["PROJETO_DIR"])
from datas import converter_data
def test_dia_31_em_abril_erro():
    with pytest.raises(ValueError):
        converter_data("31/04/2024")
def test_fevereiro_bissexto():
    assert converter_data("29/02/2024") == "2024-02-29"
def test_fevereiro_nao_bissexto_erro():
    with pytest.raises(ValueError):
        converter_data("29/02/2023")
def test_mes_13_erro():
    with pytest.raises(ValueError):
        converter_data("01/13/2024")
def test_formato_errado_erro():
    with pytest.raises(ValueError):
        converter_data("2024-03-05")
