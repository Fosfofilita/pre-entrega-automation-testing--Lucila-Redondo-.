import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.logger import logger
from utils.reader import read_users_csv

USUARIOS = read_users_csv()

MENSAJE_ERROR = "Epic sadface: Username and password do not match any user in this service"


@pytest.mark.flaky(reruns=2, reruns_delay=5)
@pytest.mark.parametrize("data", USUARIOS, ids=[u["usuario"] for u in USUARIOS])
def test_login(driver, data):
    try:
        logger.info("Iniciando prueba de login con el usuario '%s'", data["usuario"])
        login_page = LoginPage(driver)

        login_page.abrir_pagina()
        logger.info("Pagina abierta correctamente")

        login_page.login(data["usuario"], data["password"])
        logger.info("Ingreso de credenciales")

        if data["tipo_usuario"] == "True":
            assert login_page.esta_en_inventario()
            logger.info("Login exitoso")
        else:
            assert login_page.obtener_mensaje_error() == MENSAJE_ERROR
            logger.info("Prueba de mensaje de error valida")
    except Exception:
        logger.exception("Error durante la prueba de login")
        raise


def test_logout(driver):
    try:
        logger.info("Inicializando la prueba de logout")
        login_page = LoginPage(driver)
        inventory_page = InventoryPage(driver)

        login_page.abrir_pagina()
        login_page.login("standard_user", "secret_sauce")
        assert login_page.esta_en_inventario()
        logger.info("Sesion iniciada correctamente")

        inventory_page.cerrar_sesion()
        logger.info("Se hizo click en cerrar sesion")

        assert login_page.esta_en_login()
        logger.info("Logout exitoso: el usuario volvio a la pagina de login")
    except Exception:
        logger.exception("Error durante la prueba de logout")
        raise
