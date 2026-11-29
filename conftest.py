import base64
import os
import pathlib
import re
from datetime import datetime

import pytest
import pytest_html

from utils.driver_factory import crear_driver


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default=os.getenv("BROWSER", "chrome"),
        help="Navegador a usar: chrome (por defecto) o firefox",
    )


@pytest.fixture
def driver(request):
    driver = crear_driver(request.config.getoption("--browser"))

    yield driver

    driver.quit()


@pytest.fixture
def base_url():
    return "https://reqres.in/api"


@pytest.fixture
def headers():
    api_key = os.getenv("REQRES_API_KEY")
    if not api_key:
        pytest.skip("Define la variable de entorno REQRES_API_KEY para correr los tests de API")
    return {"x-api-key": api_key}


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")

        # Los tests de API no tienen driver: no hay nada que capturar
        if driver is None:
            return

        carpeta = pathlib.Path("reports/screenshots")
        carpeta.mkdir(parents=True, exist_ok=True)
        # Nombre descriptivo: fecha_hora + nombre del test (ej: 20261129_021530_test_login[admin].png)
        fecha_hora = datetime.now().strftime("%Y%m%d_%H%M%S")
        nombre = re.sub(r"[^\w\-\[\]\.]", "_", item.name)
        archivo = carpeta / f"{fecha_hora}_{nombre}.png"

        driver.save_screenshot(str(archivo))

        imagen = base64.b64encode(archivo.read_bytes()).decode("utf-8")
        extras = getattr(report, "extras", [])
        extras.append(pytest_html.extras.png(imagen, name="Screenshot"))
        report.extras = extras
