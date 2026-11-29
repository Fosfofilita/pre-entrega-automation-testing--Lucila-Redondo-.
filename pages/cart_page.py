from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CartPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def obtener_items(self):
        return self.wait.until(
            EC.presence_of_all_elements_located((By.CLASS_NAME, "cart_item"))
        )

    def obtener_nombres_productos(self):
        return [
            item.find_element(By.CLASS_NAME, "inventory_item_name").text
            for item in self.obtener_items()
        ]

    def obtener_precios_productos(self):
        return [
            float(item.find_element(By.CLASS_NAME, "inventory_item_price").text.replace("$", ""))
            for item in self.obtener_items()
        ]

    def obtener_nombre_producto(self):
        return self.wait.until(
            EC.visibility_of_element_located((By.CLASS_NAME, "inventory_item_name"))
        ).text

    def obtener_precio_producto(self):
        precio = self.wait.until(
            EC.visibility_of_element_located((By.CLASS_NAME, "inventory_item_price"))
        ).text
        return float(precio.replace("$", ""))
