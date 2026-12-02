import pytest
from utils.reader import leer_productos_json



def test_titulo(inventario):
    """El título de la página de inventario es 'Products'."""
    assert inventario.obtener_titulo() == "Products"


def test_hay_productos(inventario):
    """Hay al menos un producto visible en el inventario."""
    assert inventario.obtener_cantidad_productos() > 0


def test_contador_carrito(inventario):
    """El contador del carrito empieza en 0 y sube a 1 al agregar un producto."""
    assert inventario.obtener_contador_carrito() == 0

    inventario.agregar_primer_producto()

    assert inventario.obtener_contador_carrito() == 1

@pytest.mark.parametrize("producto", leer_productos_json(), ids=lambda p: p["nombre"])
def test_producto_en_inventario(inventario, producto):
    """Cada producto de data/products.json aparece en el inventario con su precio."""
    assert inventario.obtener_precio_producto(producto["nombre"]) == producto["precio"]

def test_ir_al_carrito(inventario, driver):
    """El ícono del carrito lleva a la página del carrito."""
    inventario.ir_al_carrito()
    assert driver.current_url == "https://www.saucedemo.com/cart.html"