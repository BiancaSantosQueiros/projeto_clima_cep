from consultas.clima import buscar_clima

def test_clima_sao_paulo():
    cidade = "São Paulo"
    resultado = buscar_clima(cidade)
    assert resultado is not None
    assert resultado["name"] == "São Paulo"

def test_clima_cidade_invalida():
    cidade = "CidadeInexistente"
    resultado = buscar_clima(cidade)
    assert resultado is None 
