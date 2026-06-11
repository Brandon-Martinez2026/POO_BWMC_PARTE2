#Fundamentos POO en python 

#Se crea una clase llamada Perro
#La clase es una plantilla para crear objetos tipo perro
class Perro:

    #Se define un metodo llamado ladrar
    #un metodo es una funcion que pertenece a una clase
    # self representa el objeto que ejecutara el metodo
    def ladrar (self):
        #muestra en pantalla el sonido que hace el perro
        print("Guau")

#se crea un objeto llamada mi_perro
# a partir de la clase Perro
mi_perro = Perro()

#El objeto mi_perro ejecuta el metodo ladrar()
#Al ejecutarlo se mostrara el mensaje guau
mi_perro.ladrar()