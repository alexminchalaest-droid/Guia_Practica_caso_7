#Caso Practico 7
from controlador import ControladorFerreteria
from vista import VistaFerreteria
from modelo import*
#Alex Minchala
#David Tenesaca

print("Hola mundo")

modelo=Ferreteria()
vista=VistaFerreteria()
controlador=ControladorFerreteria(modelo, vista)
controlador.iniciar()