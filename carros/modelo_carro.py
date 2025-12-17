class Carro:
    def __init__(self, dato_modelo, dato_color, dato_combustible, dato_puertas):
        self.modelo=dato_modelo
        self.color=dato_color
        self.combustible=dato_combustible
        self.puertas=dato_puertas

    def motor(self):
        mensaje=(f"el motor del modelo {self.modelo} con un color {self.color} usa {self.combustible}")
        return mensaje
    
    def frenar(self):
        mensaje=(f"el modelo {self.modelo} de color {self.color} esta frenando")
        return mensaje
    
    def acelerar(self):
        mensaje=(f"el modelo {self.modelo} de color {self.color} esta acelerando")

    def set_modelo(self, nuevo):
        nuevo=self.modelo
        return nuevo
    
    def get_modelo(self):
        return self.modelo