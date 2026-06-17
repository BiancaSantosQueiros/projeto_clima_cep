from consultas.cep import buscar_cep

def test_cep_valido():
    cep = "01001000"  # CEP válido
    resultado = buscar_cep(cep)
    assert resultado is not None
    assert resultado["cep"] == "01001-000"

def test_cep_invalido():
    cep = "00000000"  # CEP inválido
    resultado = buscar_cep(cep)
    assert resultado is None

    