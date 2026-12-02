from types import SimpleNamespace

import pytest

from config import ADMIN_EMAIL, ADMIN_PASSWORD
from helpers import texto_unico
from pages.login_page import LoginPage
from pages.recursos_page import RecursosPage


@pytest.fixture
def sesion_admin(driver, base_url):
    login = LoginPage(driver, base_url).open()
    login.login(ADMIN_EMAIL, ADMIN_PASSWORD)
    assert login.is_logged_in(), "No se pudo iniciar sesión: revisa config.py"
    return driver


@pytest.fixture
def recursos(sesion_admin, base_url):
    return RecursosPage(sesion_admin, base_url)


@pytest.fixture
def limpieza(recursos):

    textos = []
    yield textos
    for texto in textos:
        if recursos.existe(texto):
            recursos.eliminar(texto)


@pytest.fixture
def recurso(recursos, limpieza):
    datos = SimpleNamespace(
        titulo=texto_unico("Libro Selenium"),
        autor=texto_unico("Autor Selenium"),
        categoria="Programacion",
        cantidad=3,
    )
    limpieza.append(datos.titulo)
    recursos.crear(datos.titulo, datos.autor, datos.categoria, datos.cantidad)
    return datos