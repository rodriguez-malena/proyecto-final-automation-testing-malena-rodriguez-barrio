
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from selenium.webdriver.support import expected_conditions as EC
from pages.cart_page import CartPage
from utils.logger import logger

class InventoryPage:

    _TITULO = (By.CSS_SELECTOR, "[data-test='title']")
    _PRODUCTOS = (By.CSS_SELECTOR, "[data-test='inventory-item']")
    _BOTON_AGREGAR = (By.CSS_SELECTOR, "[data-test^='add-to-cart']")
    _LINK_CARRITO = (By.CSS_SELECTOR,"[data-test='shopping-cart-link']")
    _CONTADOR_CARRITO = (By.CSS_SELECTOR, "[data-test='shopping-cart-badge']")
    _PRECIO_PRODUCTO = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")
    _NOMBRE_PRODUCTO = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")

    def __init__(self, driver):
        self.driver = driver 
        self.wait = WebDriverWait(driver, 10)

    def obtener_titulo(self):
        titulo = self.wait.until(EC.visibility_of_element_located(self._TITULO)).text
        logger.info(f"Título de la página: '{titulo}'")
        return titulo

    def obtener_productos(self):
        return self.wait.until(EC.visibility_of_all_elements_located(self._PRODUCTOS))

    def obtener_cantidad_productos(self):
        """Obtiene la cantidad de productos visibles en la página"""
        cantidad = len(self.obtener_productos())
        logger.info(f"Productos en el inventario: {cantidad}")
        return cantidad

    def obtener_precio_producto(self, nombre):
        """Devuelve el precio (como número) del producto con ese nombre, o None si no está."""
        productos = self.obtener_productos()
        for producto in productos:
            nombre_producto = producto.find_element(*self._NOMBRE_PRODUCTO).text

            if nombre_producto == nombre:
                precio = float(producto.find_element(*self._PRECIO_PRODUCTO).text.replace("$", ""))
                logger.info(f"Precio de '{nombre}': {precio}")
                return precio

        logger.warning(f"Producto '{nombre}' no encontrado en el inventario, se devuelve None")
        return None

        
    def agregar_primer_producto(self):
        logger.info("Agregando el primer producto al carrito")
        self.driver.find_elements(*self._BOTON_AGREGAR)[0].click()

    def agregar_producto(self, nombre):
        """Agrega al carrito el producto con ese nombre. Si no existe, lanza ValueError."""
        productos = self.obtener_productos()
        for producto in productos:
            nombre_producto = producto.find_element(*self._NOMBRE_PRODUCTO).text
        
            if nombre_producto == nombre :
                logger.info(f"Agregando producto: '{nombre}'")
                producto.find_element(*self._BOTON_AGREGAR).click()
                return

        logger.error(f"No se encontró el producto: {nombre}")
        raise ValueError(f"No se encontró el producto: {nombre}")


    def ir_al_carrito(self):
        """Hace clic en el ícono del carrito y devuelve la página del carrito."""
        logger.info("Yendo al carrito")
        self.wait.until(EC.element_to_be_clickable(self._LINK_CARRITO)).click()
        return CartPage(self.driver)


    def obtener_contador_carrito(self):
        """Devuelve la cantidad que muestra el ícono del carrito, o 0 si está vacío."""
        badges = self.driver.find_elements(*self._CONTADOR_CARRITO) 

        if len(badges) == 0:
            logger.info("Contador del carrito: 0 (vacío)")
            return 0

        cantidad = int(badges[0].text)
        logger.info(f"Contador del carrito: {cantidad}")
        return cantidad

    