from modelo_animal import Animal
class AnimalTerrestre(Animal):
    def __init__(self, nombre, tamaño, edad, especie, tipo_terreno, velocidad):
        super().__init__(nombre, tamaño, edad)
        self.especie = especie
        self.tipo_terreno = tipo_terreno
        self.velocidad = velocidad

    def imprimir(self):
        descripcion_base = super().imprimir()
        return f"{descripcion_base} Vive en {self.tipo_terreno}."
    
    def mover(self):
        return f"{self.nombre} se mueve a una velocidad de {self.velocidad} km/h sobre tierra."
