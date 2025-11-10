import pytest
from eficiencia_motor import calcular_eficiencia, classificar_eficiencia, analise_motor

def test_calcular_eficiencia_valor_exato():
    assert calcular_eficiencia(900, 1000) == 90.0

def test_calcular_eficiencia_arredondamento():
    assert calcular_eficiencia(855, 1000) == 85.5

def test_calcular_eficiencia_entrada_zero_gera_erro():
    with pytest.raises(ValueError):
        calcular_eficiencia(100, 0)

def test_classificar_ie1():
    assert classificar_eficiencia(75.0) == "IE1 - Baixa eficiência"

def test_classificar_ie2():
    assert classificar_eficiencia(85.0) == "IE2 - Eficiência média"

def test_classificar_ie3():
    assert classificar_eficiencia(92.0) == "IE3 - Alta eficiência"

def test_analise_motor_integracao():
    resultado = analise_motor(880, 1000)
    assert resultado["eficiencia"] == 88.0
    assert resultado["classificacao"] == "IE2 - Eficiência média"
    assert resultado["potencia_saida"] == 880
    assert resultado["potencia_entrada"] == 1000