import pytest

from app import app, convertir


@pytest.mark.parametrize(("valor", "direccion", "esperado", "unidad"), [
    (0, "c-f", 32, "°F"),
    (100, "c-f", 212, "°F"),
    (-40, "c-f", -40, "°F"),
    (32, "f-c", 0, "°C"),
    (212, "f-c", 100, "°C"),
    (98.6, "f-c", 37, "°C"),
])
def test_conversion(valor, direccion, esperado, unidad):
    resultado, simbolo = convertir(valor, direccion)
    assert resultado == pytest.approx(esperado)
    assert simbolo == unidad


@pytest.mark.parametrize(("valor", "direccion"), [
    (float("nan"), "c-f"),
    (float("inf"), "f-c"),
    (1.7e308, "c-f"),
    (20, "invalida"),
])
def test_conversion_invalida(valor, direccion):
    with pytest.raises(ValueError):
        convertir(valor, direccion)


def test_pagina_principal():
    respuesta = app.test_client().get("/")
    assert respuesta.status_code == 200
    assert "Conversor de temperatura" in respuesta.get_data(as_text=True)


def test_formulario():
    respuesta = app.test_client().post("/", data={"temperatura": "100", "direccion": "c-f"})
    assert respuesta.status_code == 200
    assert "212 °F" in respuesta.get_data(as_text=True)


def test_formulario_texto_invalido():
    respuesta = app.test_client().post("/", data={"temperatura": "abc", "direccion": "c-f"})
    assert respuesta.status_code == 400
    assert "Ingresa una temperatura numérica." in respuesta.get_data(as_text=True)
