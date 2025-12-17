from modelo_carro import Carro
class Carro_deportivo(Carro):
    def __init__(self, dato_modelo, dato_color, dato_combustible, dato_puertas, dato_turbo):
        super().__init__(dato_modelo, dato_color, dato_combustible, dato_puertas)
        self.turbo=dato_turbo
    
    def tomar_datos(self,dato_tubo):
        self.turbo="turbo"
    
    def arranque(self):
        mensaje=(f"El carro es del modelo {self.modelo} usa combustible {self.combustible} y tiene un turbo de {self.turbo}")
        return mensaje