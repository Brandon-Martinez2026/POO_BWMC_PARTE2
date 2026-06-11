#Fundamentos de POO en python 

#Se crea la clase llamada persona
# La clase sirve como plantilla para crear objetos tipo persona
class Persona:

    #se define el metodo constructor
    # este se ejecuta automaticamente al crear un objeto
    # self representa el objeto actual
    # nombre yu edad son datos que recibira el objeto
    def __init__(self,nombre,edad):

        #Se crea el atributo nombre dentro del objeto
        #Se almacena el valor recibido dentro del parametro nombre
        self.nombre = nombre 

        #Se crea el atributo edad dentro del objeto
        #Se almacena el valor recibido dentro del parametro edad
        self.edad = edad

#Se crea un objeto llamado persona1
# Se envian datos al constructor
# nombre = carlos
# edad = 17
persona1 = Persona("Carlos",17)
#Se imprime el valor almacenado en el atributo nombre 
# del objeto personal
#El resultado que aparecera en pantalla sera carlos
print(persona1.nombre)