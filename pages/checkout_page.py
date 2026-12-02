from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from selenium.webdriver.support import expected_conditions as EC
from utils.logger import logger

class CheckoutPage:

    _NOMBRE = (By.ID, "first-name")
    _APELLIDO = (By.ID, "last-name")
    _CODIGO_POSTAL = (By.ID, "postal-code")
    _BOTON_CONTINUAR = (By.ID, "continue")
    _BOTON_FINALIZAR = (By.ID, "finish")
    _MENSAJE_CONFIRMACION = (By.CSS_SELECTOR, "[data-test='complete-header']")
    _MENSAJE_ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def completar_datos(self, nombre, apellido, codigo_postal):
        """Completa el formulario con los datos del comprador."""
        logger.info(f"Completando datos: {nombre} {apellido}, CP {codigo_postal}")
        self.wait.until(EC.visibility_of_element_located(self._NOMBRE)).send_keys(nombre)
        self.driver.find_element(*self._APELLIDO).send_keys(apellido)
        self.driver.find_element(*self._CODIGO_POSTAL).send_keys(codigo_postal)
        return self

    def continuar(self):
        """Hace clic en 'Continue' para pasar al resumen de la compra."""
        logger.info("Continuando al resumen de compra")
        self.wait.until(EC.element_to_be_clickable(self._BOTON_CONTINUAR)).click()
        return self

    def finalizar(self):
        """Hace clic en 'Finish' para confirmar la compra."""
        logger.info("Finalizando la compra")
        self.wait.until(EC.element_to_be_clickable(self._BOTON_FINALIZAR)).click()
        return self

    def obtener_mensaje_confirmacion(self):
        """Devuelve el título de la pantalla final."""
        mensaje = self.wait.until(EC.visibility_of_element_located(self._MENSAJE_CONFIRMACION)).text
        logger.info(f"Mensaje de confirmación: '{mensaje}'")
        return mensaje

    def obtener_mensaje_error(self):
        """Devuelve el mensaje de error del formulario"""
        mensaje = self.wait.until(EC.visibility_of_element_located(self._MENSAJE_ERROR)).text
        logger.info(f"Mensaje de error en checkout: '{mensaje}'")
        return mensaje
