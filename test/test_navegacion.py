from selenium import webdriver
from selenium.webdriver.common.by import By
#from utils.LoginPage import login
import pytest

#Validar titulo
def test_inventory_title(login_navegador):
    titulo = login_navegador.title
    assert titulo == "Swag Labs", "El titulo de la pagina a la que se accede no es correcto"

#Validar presencia de productos
def test_productos_visibles(login_navegador):
    productos = login_navegador.find_elements(By.CLASS_NAME,"inventory_item")
    assert len(productos) > 0

#Validar lista nombre/precio del primero
def test_ui_elements(login_navegador):
    menu = login_navegador.find_element(By.ID, "react-burger-menu-btn")
    filtro = login_navegador.find_element(By.CLASS_NAME, "product_sort_container")

    assert menu.is_displayed(), "El icono del menu no está presente en la pagina"
    assert filtro.is_displayed(), "El filtro del catalogo no está presente en la pagina"