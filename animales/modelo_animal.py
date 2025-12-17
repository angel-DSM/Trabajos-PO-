class Animal:
    def __init__(self, nombre, tamaño, edad):
        self.nombre = nombre
        self.tamaño = tamaño
        self.edad = edad

    def imprimir(self):
        return f"{self.nombre} es un {self.especie} de {self.edad} años y mide {self.tamaño}."