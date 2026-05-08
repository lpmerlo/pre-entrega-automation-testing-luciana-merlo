from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest

def test_cart(login_navegador):
    navegador = login_navegador

    #Agregar producto al carrito
    navegador.find_elements(By.CLASS_NAME, "btn_inventory")[0].click()

    #Verificar contador
    contador_cart = navegador.find_element(By.CLASS_NAME, "shopping_cart_badge")

    assert contador_cart.text == "1", "La Cantidad de productos no se agregaron correctamente"

    #Obtener nombre del primer producto
    product_name = navegador.find_elements(By.CLASS_NAME, "inventory_item_name")[0].text

    #Ir al carrito
    navegador.find_element(By.CLASS_NAME,"shopping_cart_link").click()

    #Obtener en nombre del producto en el carrito
    cart_item = navegador.find_element(By.CLASS_NAME,"inventory_item_name").text

    #Verificar el producto agregado en el carrito
    assert cart_item == product_name, "El producto agregado no coincide"

