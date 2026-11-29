from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.logger import logger
from utils.reader import read_productos_json


def _iniciar_sesion(driver):
    login_page = LoginPage(driver)
    login_page.abrir_pagina()
    login_page.login("standard_user", "secret_sauce")
    assert login_page.esta_en_inventario()


def test_cart(driver):
    try:
        logger.info("Inicializando la prueba de carrito")
        inventory_page = InventoryPage(driver)
        cart_page = CartPage(driver)

        logger.info("Iniciando sesion con credenciales validas")
        _iniciar_sesion(driver)

        logger.info("Leyendo el primer producto del JSON")
        producto = read_productos_json()[0]

        logger.info("Agregando producto del JSON al carrito")
        inventory_page.agregar_producto(producto["nombre"])

        assert inventory_page.obtener_contador_carrito() == "1"
        logger.info("Prueba de contador de carrito validada")

        logger.info("Ir a la pagina del carrito")
        inventory_page.ir_al_carrito()

        assert cart_page.obtener_nombre_producto() == producto["nombre"]
        logger.info("Prueba del nombre del producto en carrito contra JSON validada")

        assert cart_page.obtener_precio_producto() == producto["precio"]
        logger.info("Prueba del precio del producto en carrito contra JSON validada")
    except Exception:
        logger.exception("Error durante la prueba de carrito")
        raise


def test_cart_varios_productos(driver):
    try:
        logger.info("Inicializando la prueba de carrito con varios productos")
        inventory_page = InventoryPage(driver)
        cart_page = CartPage(driver)

        _iniciar_sesion(driver)

        nombres_elegidos = ["Sauce Labs Onesie", "Sauce Labs Bike Light"]
        catalogo = {p["nombre"]: p["precio"] for p in read_productos_json()}

        for nombre in nombres_elegidos:
            inventory_page.agregar_producto(nombre)
            logger.info("Producto agregado: %s", nombre)

        assert inventory_page.obtener_contador_carrito() == str(len(nombres_elegidos))
        logger.info("Contador de carrito validado")

        inventory_page.ir_al_carrito()
        assert "/cart.html" in driver.current_url

        assert cart_page.obtener_nombres_productos() == nombres_elegidos
        logger.info("Nombres de los productos en el carrito validados")

        assert cart_page.obtener_precios_productos() == [catalogo[n] for n in nombres_elegidos]
        logger.info("Precios de los productos en el carrito validados")
    except Exception:
        logger.exception("Error durante la prueba de carrito con varios productos")
        raise
