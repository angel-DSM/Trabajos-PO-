from modelo_animal import Animal
class AnimalAcuatico(Animal):
    def __init__(self, dato_nombre, dato_tamaño, dato_edad, dato_especie, dato_agua, dato_profundidad_maxima):
        super().__init__(dato_nombre, dato_tamaño, dato_edad)
        self.especie = dato_especie
        self.agua = dato_agua
        self.profundidad_maxima = dato_profundidad_maxima
        
    def imprimir(self):
        descripcion_base = super().imprimir()
        return f"{descripcion_base} Habita en agua {self.agua}."

    def nadar(self):
        return f"{self.nombre} puede nadar hasta una profundidad de {self.profundidad_maxima} metros."

    def habitad(self):
        return f"{self.nombre} vive en ambientes de agua {self.agua}."