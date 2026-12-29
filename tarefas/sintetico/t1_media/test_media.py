from media import media

def test_media_simples():
    assert media([1, 2, 3]) == 2.0

def test_media_arredonda():
    assert media([1, 2]) == 1.5

def test_lista_vazia():
    import pytest
    with pytest.raises(ValueError):
        media([])
