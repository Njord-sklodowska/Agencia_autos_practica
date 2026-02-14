#Aqui creo el molde: es un Objecto "Auto" que contiene...
# un metodo inicializador y sus atributos...
# es un método especial que se va a ejecutar cuando para convertir un objeto en texto...
 
class Auto():
    def __init__(self , marca , modelo , patente , anio ,tipo , precio ,estado):
        self.marca = marca
        self.modelo = modelo
        self.patente = patente
        self.anio = anio
        self.tipo = tipo
        self.precio = precio
        self.estado = estado

    #Attenti!!! aqui abajo uso lo que se llama un metodo especial...
    #es para debuguear (chequear que muestre por consola y verificar que esta cumpliendo con el trabajo)...
    def __str__(self):
        return f"{self.marca} - {self.modelo} - {self.patente}"