from selenium import webdriver
from selenium.webdriver.common.by import By

#Instrucciones login
def login (navegador):
    navegador.get("https://www.saucedemo.com/")

    #Ingresar Usuario
    usuario = navegador.find_element(By.ID , "user-name") #busca elemento id user-name
    usuario.send_keys("standard_user")

    #Ingresar Contraseña
    password = navegador.find_element(By.ID, "password")
    password.send_keys("secret_sauce")

    #Click boton
    boton = navegador.find_element(By.ID, "login-button")
    boton.click()