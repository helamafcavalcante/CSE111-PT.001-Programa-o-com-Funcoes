"""Testes para o projeto de química da Semana 06."""

import pytest
from pytest import approx

from S04_Projeto_quimica import criar_tabela_periodica
from S06_Projeto import (
    analisar_amostra,
    calcular_massa_molar_formula,
    calcular_numero_mols,
)
from formula import FormulaError


def test_calcular_massa_molar_formula():
    """Verifica a massa molar de fórmulas simples e com parênteses."""
    tabela = criar_tabela_periodica()

    assert calcular_massa_molar_formula("H2O", tabela) == approx(18.01528)
    assert calcular_massa_molar_formula("C6H12O6", tabela) == approx(180.15588)
    assert calcular_massa_molar_formula("Ca(OH)2", tabela) == approx(74.09268)


def test_calcular_massa_molar_formula_rejeita_formula_invalida():
    """Verifica se fórmulas vazias ou desconhecidas são rejeitadas."""
    tabela = criar_tabela_periodica()

    with pytest.raises(FormulaError):
        calcular_massa_molar_formula("", tabela)

    with pytest.raises(FormulaError):
        calcular_massa_molar_formula("H2Xx", tabela)


def test_calcular_numero_mols():
    """Verifica o cálculo da quantidade de mols."""
    assert calcular_numero_mols(18.01528, 18.01528) == approx(1.0)
    assert calcular_numero_mols(90.07794, 180.15588) == approx(0.5)


def test_calcular_numero_mols_rejeita_valores_nao_positivos():
    """Verifica se massas iguais ou inferiores a zero são rejeitadas."""
    with pytest.raises(ValueError):
        calcular_numero_mols(0, 18.01528)

    with pytest.raises(ValueError):
        calcular_numero_mols(10, 0)


def test_analisar_amostra():
    """Verifica a análise completa de uma amostra de água."""
    massa_molar, numero_mols = analisar_amostra(
        "H2O", 36.03056, criar_tabela_periodica()
    )

    assert massa_molar == approx(18.01528)
    assert numero_mols == approx(2.0)
