from pages.login_page import LoginPage
import pytest
from utils.reader import leer_usuarios_csv

@pytest.mark.parametrize("username, password", [
    ("standard_user", "secret_sauce"),
    ("admin", "admin123"),
    ("lucila","123")
])

def test_login_exitoso(driver, username, password):
    login_page = LoginPage(driver)
    driver.get("https://www.saucedemo.com/")

    login_page.login("standard_user", "secret_sauce")
    if data["tipo_usuario"] == "user_ok":
        assert "/inventory.html" in driver.current_url

    assert "/inventory.html" in driver.current_url