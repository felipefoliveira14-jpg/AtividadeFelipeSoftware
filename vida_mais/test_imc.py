import pytest
from imc import calcular_imc, classificar_imc

def test_calcular_imc_valor_correto():
   
    resultado = calcular_imc(70, 1.75)
    assert resultado == 22.86

def test_calcular_imc_arredondamento():
    resultado = calcular_imc(80, 1.80) 
    assert resultado == 24.69

def test_calcular_imc_altura_zero():
    with pytest.raises(ValueError):
        calcular_imc(70, 0)

def test_classificar_imc_abaixo_peso():
    assert classificar_imc(17.9) == "Abaixo do peso"

def test_classificar_imc_peso_normal():
    assert classificar_imc(22.0) == "Peso Normal"

def test_classificar_imc_sobrepeso():
    assert classificar_imc(27.3) == "Sobrepeso"

def test_classificar_imc_obesidade_grau_I():
    assert classificar_imc(33.0) == "Obesidade Grau I"

def test_classificar_imc_obesidade_grau_II():
    assert classificar_imc(37.0) == "Obesidade Grau II"

def test_classificar_imc_obesidade_grau_III():
    assert classificar_imc(45.0) == "Obesidade Grau III"