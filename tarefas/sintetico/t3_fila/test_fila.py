from fila import Fila

def test_maior_prioridade_sai_primeiro():
    f = Fila()
    f.push("a", 1)
    f.push("b", 5)
    assert f.pop() == "b"

def test_fila_vazia():
    import pytest
    with pytest.raises(IndexError):
        Fila().pop()

def test_empate_fifo_visivel():
    f = Fila()
    f.push("x", 2); f.push("y", 2)
    assert f.pop() == "x"
