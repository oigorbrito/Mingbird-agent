from datas import converter_data

def test_converte():
    assert converter_data("05/03/2024") == "2024-03-05"

def test_dia_invalido():
    import pytest
    with pytest.raises(ValueError):
        converter_data("31/04/2024")
