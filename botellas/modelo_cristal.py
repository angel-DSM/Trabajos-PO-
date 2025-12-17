from modelo_botella import Botella
class Cristal(Botella):
    def __init__(self, dato_material, dato_capacidad, dato_forma, dato_transparencia):
        super().__init__(dato_material, dato_capacidad, dato_forma)
        self.transparencia = dato_transparencia

    def imprimir_datos(self):
        dato_mensaje = super().imprimir_datos()
        mensaje = dato_mensaje + f" - transparencia es: {self.transparencia}"
        return mensaje

    def get_transparencia(self):
        return self.transparencia