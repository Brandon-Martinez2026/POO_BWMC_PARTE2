# BWMC
#Fundamentos de Poo 

#Se crea una clase llamada "Carro"
class Carro:

    #Constructor de la clase
    #Se ejecuta automaticamente al crear un objeto
    def __init__(self,marca,modelo):

        #Se crea el atributo marca y se guarda
        #el valor recibido en el parametro marca
        self.marca = marca

        #Se crea el atributo marca y se guarda
        #el valor recibido en el parametro marca
        self.modelo = modelo 

#Se crea un objeto llamado "Mi_carro"
#Con atributos Toyota y corolla
mi_carro = Carro("Toyota,","Corolla")

#Se imprime el atributo marca del objeto mi_carro
print(mi_carro.marca)
print(mi_carro.modelo)