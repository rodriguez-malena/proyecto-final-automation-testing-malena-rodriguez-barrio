from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from selenium.webdriver.support import expected_conditions as EC
from utils.logger import logger

class LoginPage:
    URL = "https://www.saucedemo.com/"
    _USUARIO = (By.ID, "user-name")
    _CLAVE = (By.ID, "password")
    _BOTON_LOGIN = (By.ID, "login-button")
    _MENSAJE_ERROR = (By.CSS_SELECTOR, "[data-test='error']")
    

    def __init__(self, driver):
        self.driver = driver 
        self.wait = WebDriverWait(driver, 10)

    def abrir(self): 
        """Abre la página de login de saucedemo."""
        logger.info(f"Abriendo {self.URL}")
        self.driver.get(self.URL)
        return self 
    
    def ingresar_usuario(self, usuario):
        self.wait.until(EC.visibility_of_element_located(self._USUARIO)).send_keys(usuario)

    def ingresar_clave(self, clave):
        self.wait.until(EC.visibility_of_element_located(self._CLAVE)).send_keys(clave)

    def hacer_clic_login(self):
        self.wait.until(EC.element_to_be_clickable(self._BOTON_LOGIN)).click()

    def obtener_mensaje_error(self):
        texto_error = self.wait.until(EC.visibility_of_element_located(self._MENSAJE_ERROR)).text
        logger.info(f"Mensaje de error en login: '{texto_error}'")
        return texto_error

    def ingresar(self, usuario, clave):
        """Completa usuario y clave y hace clic en Login."""
        logger.info(f"Login con usuario: '{usuario}'")
        self.ingresar_usuario(usuario)
        self.ingresar_clave(clave)
        self.hacer_clic_login()
        return self
