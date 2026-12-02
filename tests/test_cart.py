
import pytest

from pages.cart_page import CartPage
from utils.reader import leer_productos_json

@pytest.mark.parametrize("producto", leer_productos_json(), ids=lambda p: p["nombre"])
def test_producto_en_carrito(inventario, producto):
    """Al agregar un producto del JSON, aparece en el carrito y es el único."""
    inventario.agregar_producto(producto["nombre"])

    carrito = inventario.ir_al_carrito()

    # Verificar: el nombre está en la lista de nombres del carrito
    assert producto["nombre"] in carrito.obtener_nombres_productos()

    #Verificar: la cantidad de productos es 1
    assert carrito.obtener_cantidad_productos() == 1

def test_ir_al_checkout(inventario, driver):
    """Desde el carrito, el botón Checkout lleva al formulario de datos del comprador."""
    inventario.agregar_primer_producto()
    carrito = inventario.ir_al_carrito()

    carrito.ir_al_checkout()

    assert driver.current_url == "https://www.saucedemo.com/checkout-step-one.html"
    