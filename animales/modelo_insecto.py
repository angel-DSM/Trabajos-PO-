from modelo_animal import Animal
class insecto(Animal):
    def __init__(self, nombre, tamaño, edad, especie, tipo_alas, numero_patas):
        super().__init__(nombre, tamaño, edad)
        self.especie = especie
        self.tipo_alas = tipo_alas
        self.numero_patas = numero_patas

    def imprimir(self):
        descripcion_base = super().imprimir()
        return f"{descripcion_base} Es un insecto con {self.numero_patas} patas y alas de tipo {self.tipo_alas}."

    def volar(self):
        return f"{self.nombre} puede volar usando sus alas de tipo {self.tipo_alas}."

    def caminar(self):
        return f"{self.nombre} camina utilizando sus {self.numero_patas} patas."