#Fundamentos de Poo en Python

# Se crea una clase
# NombreClase debe reemplazarse por el nombre que deseamos dar a la clase
class NombreClass:

    #Se define el metodo constructor
    # __init__se ejecuta automaticamente al crear un objeto
    # self representa el objeto actual
    # atributo1 y atributo2 son parametros del constructor
    def __init__(self,atributo1,atributo2):

        #Se crea el atributo atributo1 dentro del objeto
        # Se almacena el valor recibido en el parametro atributo1.
        self.atributo1 = atributo1

        #Se crea el atributo atributo1 dentro del objeto
        # Se almacena el valor recibido en el parametro atributo1.
        self.atributo2 = atributo2
