import pytest
from selenium import webdriver
import pytest_html
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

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