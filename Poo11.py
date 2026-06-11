#Fundamentos de Poo en python 

#Se crea una clase llamada CuentaBancaria
# esta clase servira como plantilla para crear los objetos
#que representan cuentas bancarias
class CuentaBancaria:
    #Constructor de la clase
    #Se ejecuta automaticamente cuando se crea un objeto
    #saldo es un dato que recibira
    def __init__(self,saldo):
        #Se crea un atributo llamado __saldo
        #los dos guiones bajos indican encapsulamiento
        #El saldo queda protegido dentro del objeto
        self.__saldo = saldo


    #Se crea un metodo llamado mostrar_saldo
    #Este metodo permitira visualizar el saldo almacenado
    def mostrar_saldo(self):

        #muestra el valor del atributo privado __saldo
        print(self.__saldo)