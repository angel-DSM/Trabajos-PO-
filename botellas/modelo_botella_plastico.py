from modelo_botella import Botella
class Botella_plastico(Botella):
    def __init__(self, dato_material, dato_capacidad, dato_forma, dato_color, dato_tamaño):#hijo
        super().__init__(dato_material, dato_capacidad, dato_forma)#padre
        self.color = dato_color
        self.tamaño = dato_tamaño
        
    def imprimir_datos(self):
        dato_mensaje=super().imprimir_datos()
        mensaje=dato_mensaje + f"color es: {self.color} - y su tamaño es: {self.tamaño}"
        return mensaje
    
    def get_color(self):
        return self.color
    
    def set_color(self, dato_color):
        return dato_color
