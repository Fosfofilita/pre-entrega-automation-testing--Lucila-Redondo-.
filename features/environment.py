import os
import pathlib
import sys

# Permite importar "pages" y "utils" desde los steps
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

from utils.driver_factory import crear_driver  # noqa: E402


def before_scenario(context, scenario):
    context.driver = crear_driver(os.getenv("BROWSER", "chrome"))


def after_scenario(context, scenario):
    context.driver.quit()
