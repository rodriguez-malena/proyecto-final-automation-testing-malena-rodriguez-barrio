import pytest
from selenium import webdriver
import pytest_html
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
import base64
import pathlib
from datetime import datetime

@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    # Incógnito evita el aviso de "contraseña filtrada" de Chrome, que roba el foco y corta lo que se escribe
    options.add_argument("--incognito")
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(4)   

    yield driver

    driver.quit()

@pytest.fixture
def inventario(driver):
    LoginPage(driver).abrir().ingresar("standard_user", "secret_sauce")
    return InventoryPage(driver)

def pytest_html_report_title(report):
    report.title = "Proyecto Final - Automation Testing"

CARPETA_CAPTURAS = pathlib.Path(__file__).parent / "reports" / "screenshots"


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Si un test de UI falla, guarda una captura con nombre y fecha/hora y la adjunta al reporte HTML."""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver is None:
            return

        CARPETA_CAPTURAS.mkdir(parents=True, exist_ok=True)
        fecha_hora = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        archivo = CARPETA_CAPTURAS / f"{item.name}_{fecha_hora}.png"
        driver.save_screenshot(str(archivo))

        imagen = base64.b64encode(archivo.read_bytes()).decode("utf-8")
        extras = getattr(report, "extras", [])
        extras.append(pytest_html.extras.png(imagen, name="Captura"))
        report.extras = extras