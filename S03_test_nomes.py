from S03_nomes import criar_nome_completo, extrair_sobrenome, extrair_primeiro_nome
import pytest

def test_criar_nome_completo():
    assert criar_nome_completo("Helamã", "Fernandes") == "Fernandes; Helamã"
    assert criar_nome_completo("Lindolange", "Fernandes") == "Fernandes; Lindolange"
    assert criar_nome_completo("Jamile", "Cavalcante-Gomes") == "Cavalcante-Gomes; Jamile"

def test_extrair_sobrenome():
    assert extrair_sobrenome("Fernandes; Helamã") == "Fernandes"
    assert extrair_sobrenome("Fernandes; Lindolange") == "Fernandes"
    assert extrair_sobrenome("Cavalcante-Gomes; Jamile") == "Cavalcante-Gomes"

def test_extrair_primeiro_nome():
    assert extrair_primeiro_nome("Fernandes; Helamã") == "Helamã"
    assert extrair_primeiro_nome("Fernandes; Lindolange") == "Lindolange"
    assert extrair_primeiro_nome("Cavalcante-Gomes; Jamile") == "Jamile"

pytest.main(["-v", "--tb=line", "-rN", __file__])
