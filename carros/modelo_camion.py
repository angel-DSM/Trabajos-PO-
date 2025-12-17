from modelo_carro import Carro
class Camion(Carro):
    def __init__(self, dato_modelo, dato_color, dato_combustible, dato_puertas, inicio, destino, distancia):
        super().__init__(dato_modelo, dato_color, dato_combustible, dato_puertas)
        self.inicio = inicio
        self.destino = destino
        self.distancia = distancia

    def viaje(self):
        return f"Camino de {self.modelo} a {self.destino}, distancia: {self.distancia} km"
    