import pytest

from config import ADMIN_EMAIL, ADMIN_PASSWORD
from pages.login_page import LoginPage


# ---------- HU1: Como usuario quiero iniciar sesión ----------

def test_hu1_login_camino_feliz(driver, base_url):
    """Credenciales válidas -> entra a la pantalla de bienvenida."""
    page = LoginPage(driver, base_url).open()
    page.login(ADMIN_EMAIL, ADMIN_PASSWORD)
    assert page.is_logged_in()


@pytest.mark.xfail(
    reason="Defecto conocido: SIGEBI acepta cualquier contraseña "
           "(la validación se deshabilitó temporalmente por un error con el token)",
    strict=False,  # si algún día se arregla, aparece como XPASS y no rompe nada
)
def test_hu1_login_negativa_clave_incorrecta(driver, base_url):
    """Clave incorrecta -> debería mostrar error y negar el acceso."""
    page = LoginPage(driver, base_url).open()
    page.login(ADMIN_EMAIL, "ClaveIncorrecta_123")
    assert page.error_visible()
    assert not page.is_logged_in(timeout=2)


def test_hu1_login_negativa_correo_no_registrado(driver, base_url):
    """Correo que no existe -> sin acceso."""
    page = LoginPage(driver, base_url).open()
    page.login("noexiste@itla.edu.do", "Cualquiera_123")
    assert not page.is_logged_in(timeout=2)


@pytest.mark.parametrize(
    "email,password",
    [
        ("a", "x"),                          
        ("a" * 250 + "@itla.edu.do", "x"),   
        (ADMIN_EMAIL, ""),                   
    ],
    ids=["correo_1_caracter", "correo_muy_largo", "password_vacia"],
)
def test_hu1_login_limites(driver, base_url, email, password):
    """Valores en los extremos -> nunca debe dar acceso."""
    page = LoginPage(driver, base_url).open()
    page.login(email, password)
    assert not page.is_logged_in(timeout=2)