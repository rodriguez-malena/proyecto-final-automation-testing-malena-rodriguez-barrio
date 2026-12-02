def test_compra_completa(inventario):
    """Flujo completo: agregar un producto, completar los datos y finalizar la compra."""
    inventario.agregar_primer_producto()
    carrito = inventario.ir_al_carrito()
    checkout = carrito.ir_al_checkout()

    checkout.completar_datos("Malena", "Rodriguez", "1234").continuar().finalizar()

    assert checkout.obtener_mensaje_confirmacion() == "Thank you for your order!"


def test_checkout_sin_datos(inventario):
    """Continuar sin completar el formulario muestra el error de nombre obligatorio."""
    inventario.agregar_primer_producto()
    carrito = inventario.ir_al_carrito()
    checkout = carrito.ir_al_checkout()

    checkout.continuar()

    assert "First Name is required" in checkout.obtener_mensaje_error()
