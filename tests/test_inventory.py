from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.logger import logger


def test_inventory(driver):
    try:
        logger.info("Inicializando la prueba de Inventario")
        login_page = LoginPage(driver)
        inventory_page = InventoryPage(driver)

        logger.info("Ingresando a la pagina web")
        login_page.abrir_pagina()

        logger.info("Ingresando credenciales para iniciar sesion")
        login_page.login("standard_user", "secret_sauce")
        logger.info("Sesion iniciada correctamente")

        productos = inventory_page.obtener_productos()
        logger.info("Productos de la pagina web capturados")

        assert len(productos) > 0
        logger.info("Prueba de cantidad de productos validada")

        assert inventory_page.obtener_nombre_primer_producto() == "Sauce Labs Backpack"
        assert inventory_page.obtener_precio_primer_producto() == "$29.99"
        logger.info("Prueba de integridad de la informacion de los productos validada")

        assert inventory_page.menu_visible()
        logger.info("Prueba de visibilidad del menu en la pagina validada")

        assert inventory_page.filtro_visible()
        logger.info("Prueba de visibilidad del filtro en la pagina validada")
    except Exception:
        logger.exception("Error durante la prueba de Inventario")
        raise


def test_ordenar_por_precio_menor_a_mayor(driver):
    try:
        logger.info("Inicializando la prueba de ordenamiento por precio")
        login_page = LoginPage(driver)
        inventory_page = InventoryPage(driver)

        login_page.abrir_pagina()
        login_page.login("standard_user", "secret_sauce")
        logger.info("Sesion iniciada correctamente")

        inventory_page.ordenar_por_precio_menor_a_mayor()
        logger.info("Filtro aplicado: precio de menor a mayor")

        precios = inventory_page.obtener_precios()
        logger.info("Precios obtenidos: %s", precios)

        assert len(precios) > 1
        assert precios == sorted(precios)
        logger.info("Prueba de ordenamiento por precio validada")
    except Exception:
        logger.exception("Error durante la prueba de ordenamiento por precio")
        raise
