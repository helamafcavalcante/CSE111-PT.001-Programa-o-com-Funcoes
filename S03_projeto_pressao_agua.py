"""adicionei o teste de conversão de kPa para MCA"""
from S03_fluxo_de_agua import calc_altura_coluna_agua, calc_num_reynolds, calc_perda_pressao_conexoes, calc_perda_pressao_reducao_tubo, calc_perda_pressao_tubo, calc_pressao_pela_altura, converter_kpa_para_mca
from pytest import approx
import pytest

def test_calc_altura_coluna_agua():
    assert calc_altura_coluna_agua(0.0, 0.0) == 0.0
    assert calc_altura_coluna_agua(0.0, 10.0) == 7.5
    assert calc_altura_coluna_agua(25.0, 0.0) == 25.0
    assert calc_altura_coluna_agua(48.3, 12.8) == 57.9

def test_calc_pressao_pela_altura():
    assert calc_pressao_pela_altura(0.0) == approx(0.000, abs=0.001)
    assert calc_pressao_pela_altura(30.2) == approx(295.628, abs=0.001)
    assert calc_pressao_pela_altura(50.0) == approx(489.450, abs=0.001)

def test_converter_kpa_para_mca():
    assert converter_kpa_para_mca(0.0) == approx(0.000, abs=0.001)
    assert converter_kpa_para_mca(100.0) == approx(10.215, abs=0.001)
    assert converter_kpa_para_mca(500.0) == approx(51.078, abs=0.001)

def test_calc_perda_pressao_tubo():
    assert calc_perda_pressao_tubo(0.048692, 0.00, 0.018, 1.75) == approx(0.000, abs=0.001)
    assert calc_perda_pressao_tubo(0.048692, 200.00, 0.018, 1.75) == approx(-113.008, abs=0.001)
    assert calc_perda_pressao_tubo(0.286870, 1000.00, 0.013, 1.65) == approx(-61.576, abs=0.001)

def test_calc_perda_pressao_conexoes():
    assert calc_perda_pressao_conexoes(0.00, 3) == approx(0.000, abs=0.001)
    assert calc_perda_pressao_conexoes(1.65, 0) == approx(0.000, abs=0.001)
    assert calc_perda_pressao_conexoes(1.65, 2) == approx(-0.109, abs=0.001)
    assert calc_perda_pressao_conexoes(1.75, 2) == approx(-0.122, abs=0.001)
    assert calc_perda_pressao_conexoes(1.75, 5) == approx(-0.306, abs=0.001)

def test_calc_num_reynolds():
    assert calc_num_reynolds(0.048692, 0.00) == approx(0, abs=1)
    assert calc_num_reynolds(0.048692, 1.65) == approx(80069, abs=1)
    assert calc_num_reynolds(0.048692, 1.75) == approx(84922, abs=1)
    assert calc_num_reynolds(0.286870, 1.65) == approx(471729, abs=1)
    assert calc_num_reynolds(0.286870, 1.75) == approx(500318, abs=1)

def test_calc_perda_pressao_reducao_tubo():
    assert calc_perda_pressao_reducao_tubo(0.28687, 0.00, 1, 0.048692) == approx(0.000, abs=0.001)
    assert calc_perda_pressao_reducao_tubo(0.28687, 1.65, 471729, 0.048692) == approx(-163.744, abs=0.001)
    assert calc_perda_pressao_reducao_tubo(0.28687, 1.75, 500318, 0.048692) == approx(-184.182, abs=0.001)

pytest.main(["-v", "--tb=line", "-rN", __file__])