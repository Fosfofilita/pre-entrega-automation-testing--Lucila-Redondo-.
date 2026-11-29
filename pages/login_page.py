from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class LoginPage:
    URL = "https://www.saucedemo.com/"

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def abrir_pagina(self):
        self.driver.get(self.URL)

    def ingresar_usuario(self, usuario):
        self.wait.until(EC.presence_of_element_located((By.ID, "user-name"))).send_keys(usuario)

    def ingresar_password(self, password):
        self.driver.find_element(By.ID, "password").send_keys(password)

    def hacer_click_login(self):
        self.driver.find_element(By.ID, "login-button").click()

    def obtener_mensaje_error(self):
        texto_error = self.wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, ".error > h3"))
        )
        return texto_error.text

    def esta_en_inventario(self):
        try:
            self.wait.until(EC.url_contains("/inventory.html"))
            return True
        except TimeoutException:
            return False

    def esta_en_login(self):
        try:
            self.wait.until(EC.visibility_of_element_located((By.ID, "login-button")))
            return True
        except TimeoutException:
            return False

    def login(self, usuario, password):
        self.ingresar_usuario(usuario)
        self.ingresar_password(password)
        self.hacer_click_login()
