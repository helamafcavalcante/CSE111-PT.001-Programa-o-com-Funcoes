from S03_endereco import extrair_cidade, extrair_cep, extrair_estado
import pytest

def test_extrair_cidade():
    assert extrair_cidade("Av. Santos Dumont, 7771 - Barrio - De Lourdes, Fortaleza - CE, 60177-415") == "Fortaleza"
    assert extrair_cidade("R. Dr. José de Góes, 280 - Parnamirim, Recife - PE, 52060-380") == "Recife"
    assert extrair_cidade("Av. Prof. Francisco Morato, 2390 - Caxingui, São Paulo - SP, 05512-300") == "São Paulo"

def test_extrair_estado():
    assert extrair_estado("Av. Santos Dumont, 7771 - Barrio - De Lourdes, Fortaleza - CE, 60177-415") == "CE"
    assert extrair_estado("R. Dr. José de Góes, 280 - Parnamirim, Recife - PE, 52060-380") == "PE"
    assert extrair_estado("Av. Prof. Francisco Morato, 2390 - Caxingui, São Paulo - SP, 05512-300") == "SP"

def test_extrair_cep():
    assert extrair_cep("Av. Santos Dumont, 7771 - Barrio - De Lourdes, Fortaleza - CE, 60177-415") == "60177-415"
    assert extrair_cep("R. Dr. José de Góes, 280 - Parnamirim, Recife - PE, 52060-380") == "52060-380"
    assert extrair_cep("Av. Prof. Francisco Morato, 2390 - Caxingui, São Paulo - SP, 05512-300") == "05512-300"

pytest.main(["-v", "--tb=line", "-rN", __file__])