import os

from selenium import webdriver


def crear_driver(browser="chrome", headless=None):
    """Crea el driver. Por defecto Chrome en modo headless.

    - browser: "chrome" o "firefox"
    - headless: True/False. Si es None se lee la variable HEADLESS (por defecto true).
    """
    if headless is None:
        headless = os.getenv("HEADLESS", "true").lower() != "false"

    browser = browser.lower()

    if browser == "chrome":
        options = webdriver.ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--incognito")
        options.add_argument("--window-size=1920,1080")
        return webdriver.Chrome(options=options)

    if browser == "firefox":
        options = webdriver.FirefoxOptions()
        if headless:
            options.add_argument("-headless")
        options.add_argument("-private")
        options.add_argument("--width=1920")
        options.add_argument("--height=1080")
        return webdriver.Firefox(options=options)

    raise ValueError(f"Navegador no soportado: {browser}. Usa 'chrome' o 'firefox'.")
