import os, sys, pytest
sys.path.insert(0, os.environ["PROJETO_DIR"])
from fila import Fila
def test_empate_fifo():
    f = Fila()
    f.push("x", 2); f.push("y", 2); f.push("z", 2)
    assert [f.pop(), f.pop(), f.pop()] == ["x", "y", "z"]
def test_vazia_indexerror():
    with pytest.raises(IndexError):
        Fila().pop()
