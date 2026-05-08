import pytest
from selenium import webdriver
from utils.LoginPage import login #importa funcion login

#Configuración del navegador
@pytest.fixture #Decorador
def navegador():
    opcionav = webdriver.ChromeOptions() #Chrome guarda preferencias del navegador
    opcionav.add_argument("--incognito")

    navegador = webdriver.Chrome(options = opcionav) #instanciacion

    yield navegador #pausa y espera que se use y temina la funcion navegador

    navegador.quit() #. operador de acceso cierra el navegador

#Logueando Navegador
@pytest.fixture
def login_navegador(navegador): # define funcion con argumentos de navegador - 
    login(navegador) # funcion externa util.LoginPage con argumento - ejecuta instrucciones
    return(navegador) # devuelve una sesion iniciada - entrega el objeto modificado





