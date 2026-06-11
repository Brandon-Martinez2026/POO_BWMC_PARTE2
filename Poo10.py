#Fundamentos de POO en python 

#Se crea una clase llamada persona
#La clase sirve como plantilla para crear objetos
class Persona:

    #Se define un metodo llamado saludar
    # self representa al objeto que ejecuta el metodo
    # nombre es un parametro que recibira informacion cuando el metodo sea llamado
    def saludar(self,nombre):
            
            #se muestra un mensaje en pantalla 
            # la f antes de las comillas nos indica una f-string
            #Permite insertar el valor de la variable nombre dentro del texto
            print(f"Hola, {nombre}")

#Se crea un objeto llamado p a partir de la clase persona
p = Persona()

#El objeto p ejecuta el metodo saludar()
#Se envia el valor "ana" como argumento al parametro nombre 
p.saludar("carlits")