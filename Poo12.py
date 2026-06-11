#Fundamentos de Poo en python

 #Se crea una clase llamada Animal
#Esta sera la clase padre o superclase
class Animal:
    #Se define el metodo llamado sonido
    def sonido(self):
        #retorna el txt sonido generico
        return "Sonido generico"

#Se crea una clase llamada Perro
#Entre parentesis se indica que perro hereda de animal
#Perro se convierte en la clase hija o subclase
class Perro(Animal):

    #Se crea nuevamente el metodo sonido
    #este metodo reemplaza al metodo sonido heredado de Animal
    def sonido(self):
        return("Guau")
    
#se crea un objeto llamado mi_perro
#utilizando la clase perro
mi_perro = Perro()

#Se ejecuta el metodo sonido en mi_perro
print(mi_perro.sonido)