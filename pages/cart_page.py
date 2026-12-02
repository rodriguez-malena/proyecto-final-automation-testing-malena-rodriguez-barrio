from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from selenium.webdriver.support import expected_conditions as EC
from utils.logger import logger

class CartPage:

    _NOMBRE_PRODUCTO = (By.CSS_SELECTOR, '[data-test="inventory-item-name"]')
    _PRODUCTOS = (By.CSS_SELECTOR, '[data-test="inventory-item"]')
    _BOTON_CHECKOUT = (By.ID, "checkout")

    def __init__(self, driver):
        self.driver = driver 
        self.wait = WebDriverWait(driver, 10)

    def obtener_nombres_productos(self):
        elementos = self.wait.until(EC.visibility_of_all_elements_located(self._NOMBRE_PRODUCTO))
        nombres = [elemento.text for elemento in elementos]
        logger.info(f"Productos en el carrito: {nombres}")
        return nombres


    def obtener_cantidad_productos(self):
        cantidad = len(self.driver.find_elements(*self._PRODUCTOS))
        logger.info(f"Cantidad de productos en el carrito: {cantidad}")
        return cantidad


    def ir_al_checkout(self):
        """Hace clic en Checkout y devuelve la página de checkout."""
        logger.info("Yendo al checkout")
        self.wait.until(EC.element_to_be_clickable(self._BOTON_CHECKOUT)).click()
        from pages.checkout_page import CheckoutPage
        return CheckoutPage(self.driver)

