import pytest
from selenium import webdriver
import pytest_html
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
import base64
import pathlib
from datetime import datetime
from utils.logger import logger

@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(4)
    logger.info("Navegador abierto")

    yield driver

    driver.quit()
    logger.info("Navegador cerrado")

@pytest.fixture
def inventario(driver):
    LoginPage(driver).abrir().ingresar("standard_user", "secret_sauce")
    return InventoryPage(driver)

@pytest.fixture(autouse=True)
def registrar_test(request):
    logger.info(f"===== INICIO {request.node.name} =====")
    yield


def pytest_html_report_title(report):
    report.title = "Proyecto Final - Automation Testing"

CARPETA_CAPTURAS = pathlib.Path(__file__).parent / "reports" / "screenshots"


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Si un test de UI falla, guarda una captura con nombre y fecha/hora y la adjunta al reporte HTML."""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call":
        if report.passed:
            logger.info(f"RESULTADO {item.name}: PASSED")
        elif report.failed:
            logger.error(f"RESULTADO {item.name}: FAILED - {call.excinfo.value}")

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver is None:
            return

        CARPETA_CAPTURAS.mkdir(parents=True, exist_ok=True)
        fecha_hora = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        archivo = CARPETA_CAPTURAS / f"{item.name}_{fecha_hora}.png"
        driver.save_screenshot(str(archivo))
        logger.info(f"Captura guardada en {archivo}")

        imagen = base64.b64encode(archivo.read_bytes()).decode("utf-8")
        extras = getattr(report, "extras", [])
        extras.append(pytest_html.extras.png(imagen, name="Captura"))
        report.extras = extras


@pytest.fixture
def api_url():
    """URL base de la API pública JSONPlaceholder."""
    return "https://jsonplaceholder.typicode.com"