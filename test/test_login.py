from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

def test_login(login_navegador):
    try:
        navegador = login_navegador

        assert "/inventory.html" in navegador.current_url, "No se redirigió al inventario"
    except Exception as e:
        print (f"Error en test_login: {e}")
        raise

