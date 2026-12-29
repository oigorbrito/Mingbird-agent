import os, sys, pytest
sys.path.insert(0, os.environ["PROJETO_DIR"])
from media import media
def test_meio_sobe():
    assert media([0.125]) == 0.13
def test_vazia_erro():
    with pytest.raises(ValueError):
        media([])
