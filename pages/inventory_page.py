
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from selenium.webdriver.support import expected_conditions as EC
from pages.cart_page import CartPage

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
        return titulo

    def obtener_productos(self):
        return self.wait.until(EC.visibility_of_all_elements_located(self._PRODUCTOS))

    def obtener_cantidad_productos(self):
        """Obtiene la cantidad de productos visibles en la página"""
        return len(self.obtener_productos())

    def obtener_precio_producto(self, nombre):
        """Devuelve el precio (como número) del producto con ese nombre, o None si no está."""
        productos = self.obtener_productos()
        for producto in productos:
            nombre_producto = producto.find_element(*self._NOMBRE_PRODUCTO).text

            if nombre_producto == nombre:
                precio = producto.find_element(*self._PRECIO_PRODUCTO).text
                return float(precio.replace("$", ""))
        return None

        
    def agregar_primer_producto(self):
        self.driver.find_elements(*self._BOTON_AGREGAR)[0].click()

    def agregar_producto(self, nombre):
        """Agrega al carrito el producto con ese nombre. Si no existe, lanza ValueError."""
        productos = self.obtener_productos()
        for producto in productos:
            nombre_producto = producto.find_element(*self._NOMBRE_PRODUCTO).text
        
            if nombre_producto == nombre :
                producto.find_element(*self._BOTON_AGREGAR).click()
                return
            
        raise ValueError(f"No se encontró el producto: {nombre}")


    def ir_al_carrito(self):
        """Hace clic en el ícono del carrito y devuelve la página del carrito."""
        self.wait.until(EC.element_to_be_clickable(self._LINK_CARRITO)).click()
        return CartPage(self.driver)


    def obtener_contador_carrito(self):
        """Devuelve la cantidad que muestra el ícono del carrito, o 0 si está vacío."""
        badges = self.driver.find_elements(*self._CONTADOR_CARRITO) 

        if len(badges) == 0:
            return 0

        return int(badges[0].text)

    