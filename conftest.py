import pytest
from selenium import webdriver
import pytest_html
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

@pytest.fixture
def driver():
    driver = webdriver.Chrome()  
    driver.implicitly_wait(4)   

    yield driver

    driver.quit()

@pytest.fixture
def inventario(driver):
    LoginPage(driver).abrir().ingresar("standard_user", "secret_sauce")
    return InventoryPage(driver)