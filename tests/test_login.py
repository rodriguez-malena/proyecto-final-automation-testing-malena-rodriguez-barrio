import pytest

from pages.login_page import LoginPage
from utils.reader import leer_usuarios_csv


@pytest.mark.parametrize(
    "data",
    leer_usuarios_csv(),
    ids=["login_valido", "usuario_bloqueado", "clave_incorrecta", "sin_usuario", "sin_clave"],
)
def test_login(driver, data):
    """Login con los casos de data/login.csv: el válido entra al inventario y los inválidos muestran su error."""
    login_page = LoginPage(driver)
    login_page.abrir()

    login_page.ingresar(data["usuario"], data["clave"])

    if data["error_esperado"] == "":
        assert "/inventory.html" in driver.current_url
    else:
        assert data["error_esperado"] in login_page.obtener_mensaje_error()
