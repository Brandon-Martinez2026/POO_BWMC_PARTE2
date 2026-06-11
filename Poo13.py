class Perro():

    #metodo sonido
    #devuelve guau
    def sonido(self):
        #retorna la palabra
        return("Guau")
    
class Gato():

    #Se crea nuevamente el metodo sonido
    #Tiene el mismo nombre del metodo perro
    def sonido(self):
        #retorna la palabra miau
        return("Miau")
    
#SE crea una lista llamada animales
animales = [Perro(),Gato()]

#Se recorre cada objeto almacenado en la lista
for animal in animales:
    #Se ejecuta el metodo sonido de cada objeto
    print(animal.sonido())