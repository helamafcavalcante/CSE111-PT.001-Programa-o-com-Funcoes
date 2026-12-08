import csv
import pytest
from pytest import approx
from S07_Projeto_final import FormulaError, analisar_amostra, calcular_composicao_percentual, calcular_massa_molar_formula, calcular_numero_mols, criar_tabela_periodica, salvar_historico_csv

def test_calcular_massa_molar_formula():
    tabela = criar_tabela_periodica()
    assert calcular_massa_molar_formula('H2O', tabela) == approx(18.01528)
    assert calcular_massa_molar_formula('C6H12O6', tabela) == approx(180.15588)
    assert calcular_massa_molar_formula('Ca(OH)2', tabela) == approx(74.09268)

def test_calcular_massa_molar_formula_rejeita_formula_invalida():
    tabela = criar_tabela_periodica()
    with pytest.raises(FormulaError):
        calcular_massa_molar_formula('', tabela)
    with pytest.raises(FormulaError):
        calcular_massa_molar_formula('H2Xx', tabela)

def test_calcular_numero_mols():
    assert calcular_numero_mols(18.01528, 18.01528) == approx(1.0)
    assert calcular_numero_mols(90.07794, 180.15588) == approx(0.5)
    assert calcular_numero_mols(37.04634, 74.09268) == approx(0.5)

def test_calcular_numero_mols_rejeita_valores_nao_positivos():
    with pytest.raises(ValueError):
        calcular_numero_mols(0, 18.01528)
    with pytest.raises(ValueError):
        calcular_numero_mols(10, 0)
    with pytest.raises(ValueError):
        calcular_numero_mols(-5, 18.01528)

def test_calcular_composicao_percentual():
    tabela = criar_tabela_periodica()
    comp_agua = calcular_composicao_percentual('H2O', tabela)
    assert comp_agua['H'] == approx(11.18983, rel=0.0001)
    assert comp_agua['O'] == approx(88.81017, rel=0.0001)
    comp_glicose = calcular_composicao_percentual('C6H12O6', tabela)
    assert comp_glicose['C'] == approx(40.001, rel=0.0001)
    assert sum(comp_glicose.values()) == approx(100.0)

def test_analisar_amostra():
    tabela = criar_tabela_periodica()
    resultado_agua = analisar_amostra('H2O', 36.03056, tabela)
    assert resultado_agua['massa_molar'] == approx(18.01528)
    assert resultado_agua['numero_mols'] == approx(2.0)
    resultado_hidroxido = analisar_amostra('Ca(OH)2', 148.18536, tabela)
    assert resultado_hidroxido['massa_molar'] == approx(74.09268)
    assert resultado_hidroxido['numero_mols'] == approx(2.0)

def test_salvar_historico_csv(tmp_path):
    tabela = criar_tabela_periodica()
    arquivo_csv = tmp_path / 'teste_historico.csv'
    res1 = analisar_amostra('H2O', 18.01528, tabela)
    res2 = analisar_amostra('C6H12O6', 180.15588, tabela)
    caminho1 = salvar_historico_csv(res1, arquivo_csv)
    caminho2 = salvar_historico_csv(res2, arquivo_csv)
    assert caminho1 == str(arquivo_csv)
    assert caminho2 == str(arquivo_csv)
    with arquivo_csv.open(mode='r', encoding='utf-8') as f:
        linhas = list(csv.reader(f))
    assert len(linhas) == 3
    assert linhas[1][1] == 'H2O'
    assert linhas[2][1] == 'C6H12O6'