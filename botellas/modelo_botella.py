class Botella:
    def __init__(self, dato_material, dato_capacidad, dato_forma):
        self.material=dato_material
        self.capacidad=dato_capacidad
        self.forma=dato_forma
        
    def contener_liquido(self, dato_liquido):
        mensaje = f"se almacena solo : {dato_liquido} en un material de {self.material} - con una cacidad de: {self.capacidad} - con una forma de: {self.forma}"
        return mensaje
    #geters-conseguir
    def get_material(self):
        return self.material
    #set- colocar
    def set_material(self, dato_material):
        return dato_material
    
    def imprimir_datos(self, imprimir_datos):
        imprimir_datos = f"nombre del material {self.material} - capacidad es de {self.capacidad}"
        return imprimir_datos